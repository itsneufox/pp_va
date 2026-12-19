"""Run with pp_kit_tests."""


def tests(run):
    for level in (0, 1):
        run(f"forwarding, -O{level}", "runtime", flags=[f"-O{level}"], expected=[
            "PP_VA_PRINTF_CHECK Alice 42 1.25%",
            "PP_VA_PRINTF_LITERAL %d %%",
        ])
        # The script uses the spread in ways that must stop the code.
        run(f"spreading, -O{level}", "spread", flags=[f"-O{level}"], errors=[10] * 257, expected=["PP_VA_SPREAD_PRINTF works 42"])
