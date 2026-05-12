import subprocess
import sys
from pathlib import Path


SCRIPT = Path(__file__).with_name("cat.py")


def run_cat(output_path, *input_paths):
    subprocess.run(
        [sys.executable, str(SCRIPT), str(output_path), *map(str, input_paths)],
        check=True,
        text=True,
        capture_output=True,
    )
    return output_path.read_text(encoding="utf-8")


def test_c_output_gets_banner_includes_and_staticized_helpers(tmp_path):
    source = tmp_path / "cart.c"
    source.write_text(
        "\n".join(
            [
                "#include <stdint.h>",
                "extern int public_symbol;",
                "extern int __osPrivateSymbol;",
                "void __cart_reset(void) {}",
                "int __cart_status(void) { return 1; }",
                "u32 __cart_word(void) { return __cart_rd(0); }",
                "u64 __cart_double(void) { __cart_wr(0, 1); return 2; }",
                "unsigned char __cart_byte(void) { return 3; }",
                "#define IO_WRITE(addr, value) do_something(addr, value)",
                "__attribute__((aligned(16)))",
                "\tuint32_t local;",
                "",
            ]
        ),
        encoding="utf-8",
    )

    output = run_cat(tmp_path / "merged.c", source)

    assert "Adapted for use with libdragon" in output
    assert '#include "libcart/cart.h"' in output
    assert "#include <stdint.h>" not in output
    assert "extern int public_symbol;" not in output
    assert "extern int __osPrivateSymbol;" in output
    assert "static void __cart_reset(void) {}" in output
    assert "static int __cart_status(void) { return 1; }" in output
    assert "static uint32_t __cart_word(void) { return io_read(0); }" in output
    assert "static uint64_t __cart_double(void) { io_write(0, 1); return 2; }" in output
    assert "static unsigned char __cart_byte(void) { return 3; }" in output
    assert "#define IO_WRITE(addr, value\\\n        ) do_something(addr, value)" in output
    assert "__attribute__((aligned(16))) " in output
    assert "    uint32_t local;" in output


def test_non_ultra64_conditionals_keep_libdragon_branches(tmp_path):
    source = tmp_path / "conditionals.h"
    source.write_text(
        "\n".join(
            [
                "#ifdef _ULTRA64",
                "u32 ultra_only;",
                "#else",
                "u32 libdragon_else;",
                "#endif",
                "#ifndef _ULTRA64",
                "u64 libdragon_ifndef;",
                "#else",
                "u64 ultra_else;",
                "#endif",
                "#ifdef __GNUC__",
                "u16 gnu_line;",
                "#else",
                "u16 non_gnu_line;",
                "#endif",
                "",
            ]
        ),
        encoding="utf-8",
    )

    output = run_cat(tmp_path / "merged.h", source)

    assert "uint32_t libdragon_else;" in output
    assert "uint64_t libdragon_ifndef;" in output
    assert "uint16_t gnu_line;" in output
    assert "ultra_only" not in output
    assert "ultra_else" not in output
    assert "non_gnu_line" not in output
    assert "#ifdef _ULTRA64" not in output
    assert "#ifndef _ULTRA64" not in output
    assert "#ifdef __GNUC__" not in output


def test_header_output_keeps_guards_but_drops_libcart_private_defines(tmp_path):
    header = tmp_path / "cart_header.h"
    header.write_text(
        "\n".join(
            [
                "#ifndef __CART_HEADER_H__",
                "#define __CART_HEADER_H__",
                "typedef unsigned int u32;",
                "#define __cart_private 1",
                "u32 public_value;",
                "",
                "",
                "u16 other_value;",
                "#endif /* __CART_HEADER_H__ */",
                "",
            ]
        ),
        encoding="utf-8",
    )

    output = run_cat(tmp_path / "merged.h", header)

    assert "#ifndef __CART_HEADER_H__" in output
    assert "#define __CART_HEADER_H__" in output
    assert "#endif /* __CART_HEADER_H__ */" in output
    assert "typedef unsigned int u32;" not in output
    assert "#define __cart_private 1" not in output
    assert "uint32_t public_value;" in output
    assert "uint16_t other_value;" in output
    assert "\n\n\n" not in output
