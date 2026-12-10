# Reproducible console builds

This change adds a Linux full-engine PS2 build alongside the existing Windows scripts and demo Makefile. It does not change renderer, resources, physics, active audio player or gameplay.

- Run `make -f Makefile.ps2-engine -j2` with PS2DEV, PS2SDK and gsKit installed, including audsrv.irx and mpg123/zlib ports.
- Run `python3 ps2/tools/run_host_tests.py` on Linux with a C compiler and mpg123 development headers. It runs 12 existing smoke tests.
- GitHub Actions compiles and links the full PS2 ELF and PSP EBOOT using pinned official toolchain images; the existing 3DS build is unchanged.
- The obsolete MP3-only translation unit is disabled because glob-based builds otherwise link duplicate audio symbols. The active music_player.c is unchanged.

The CI ELF is an uncertified build artifact, not a packaged release. Existing resource packaging and hardware boot diagnostics remain necessary. No real-console FPS or visual certification is claimed.
