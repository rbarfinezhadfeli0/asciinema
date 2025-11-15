# Documentation Verification Report

**Generated:** 2025-11-15T12:58:51.678215

---

## Summary

- **Repository:** http://local_proxy@127.0.0.1:53998/git/rbarfinezhadfeli0/asciinema
- **Commit:** a4beb8727200f4dad0827a6fe5d03117fd98037b
- **Files Scanned:** 74
- **Documentation Files Created:** 190
- **Total Bytes:** 871,060
- **Estimated Words:** 72,881

---

## File Breakdown

- **Documentation files (_docs.md):** 74
- **Keyword files (_kw.md):** 74
- **Index files (index.md):** 14
- **Other files:** 28

---

## Link Validation

- **Total Links Checked:** 1563
- **Broken Links:** 16

### Broken Links

1. **index.md**
   - Link: `[Verification Report](./verification_report.md)`

2. **comprehensive_book.md**
   - Link: `[ISSUE_TEMPLATE](./ISSUE_TEMPLATE/doc.md)`

3. **comprehensive_book.md**
   - Link: `[workflows](./workflows/doc.md)`

4. **comprehensive_book.md**
   - Link: `[documentation](./CHANGELOG.md_docs.md)`

5. **comprehensive_book.md**
   - Link: `[documentation](./alis.rs_docs.md)`

6. **comprehensive_book.md**
   - Link: `[asciicast](./asciicast/doc.md)`

7. **comprehensive_book.md**
   - Link: `[cmd](./cmd/doc.md)`

8. **comprehensive_book.md**
   - Link: `[encoder](./encoder/doc.md)`

9. **comprehensive_book.md**
   - Link: `[tty](./tty/doc.md)`

10. **comprehensive_book.md**
   - Link: `[casts](./casts/doc.md)`

11. **assets/asciinema-player.min.js_docs.md**
   - Link: `[E](E)`

12. **assets/asciinema-player.min.js_docs.md**
   - Link: `[e]((()`

13. **root/CHANGELOG.md_docs.md**
   - Link: `[8;H;Wt`)
* Prevented recording to stdout when it's a TTY
* Added target file permission checks to avoid ugly errors
* Removed named pipe re-opening, which was causing hangs in certain scenarios
* Improved PTY/TTY data reading - it goes in bigger chunks now (256 kb)
* Fixed deadlock in PTY writes (thanks @Low-power)
* Improved input forwarding from stdin
* Ignored OSC responses in recorded stdin stream

## 2.2.0 (2022-05-07)

* Added official support for Python 3.8, 3.9, 3.10
* Dropped official support for Python 3.5
* Added `--cols` / `--rows` options for overriding size of pseudo-terminal reported to recorded program
* Improved behaviour of `--append` when output file doesn't exist
* Keyboard input is now explicitly read from a TTY device in addition to stdin (when stdin != TTY)
* Recorded program output is now explicitly written to a TTY device instead of stdout
* Dash char (`-`) can now be passed as output filename to write asciicast to stdout
* Diagnostic messages are now printed to stderr (without colors when stderr != TTY)
* Improved robustness of writing asciicast to named pipes
* Lots of codebase modernizations (many thanks to Davis @djds Schirmer!)
* Many other internal refactorings

## 2.1.0 (2021-10-02)

* Ability to pause/resume terminal capture with `C-\` key shortcut
* Desktop notifications - only for the above pause feature at the moment
* Removed dependency on tput/ncurses (thanks @arp242 / Martin Tournoij!)
* ASCIINEMA_REC env var is back (thanks @landonb / Landon Bouma!)
* Terminal answerbacks (CSI 6 n) in `asciinema cat` are now hidden (thanks @djpohly / Devin J. Pohly!)
* Codeset detection works on HP-UX now (thanks @michael-o / Michael Osipov!)
* Attempt at recording to existing file suggests use of `--overwrite` option now
* Upload for users with very long `$USER` is fixed
* Added official support for Python 3.8 and 3.9
* Dropped official support for EOL-ed Python 3.4 and 3.5

## 2.0.2 (2019-01-12)

* Official support for Python 3.7
* Recording is now possible on US-ASCII locale (thanks Jean-Philippe @jpouellet Ouellet!)
* Improved Android support (thanks Fredrik @fornwall Fornwall!)
* Possibility of programatic recording with `asciinema.record_asciicast` function
* Uses new JSON response format added recently to asciinema-server
* Tweaked message about how to stop recording (thanks Bachynin @vanyakosmos Ivan!)
* Added proper description and other metadata to Python package (thanks @Crestwave!)

## 2.0.1 (2018-04-04)

* Fixed example in asciicast v2 format doc (thanks Josh "@anowlcalledjosh" Holland!)
* Replaced deprecated `encodestring` (since Python 3.1) with `encodebytes` (thanks @delirious-lettuce!)
* Fixed location of config dir (you can `mv ~/.asciinema ~/.config/asciinema`)
* Internal refactorings

## 2.0 (2018-02-10)

This major release brings many new features, improvements and bugfixes. The most
notable ones:

* new [asciicast v2 file format](doc/asciicast-v2.md)`

14. **root/CHANGELOG.md_docs.md**
   - Link: `[asciicast file format](doc/asciicast-v1.md)`

15. **root/generate_docs.py_docs.md**
   - Link: `[{filepath}](./{Path(filepath)`

16. **root/README.md_docs.md**
   - Link: `[LICENSE](./LICENSE)`

---

## Processing Errors

✓ No errors encountered during processing!

---

## File Checksums (Sample)

SHA256 checksums for verification:

- **.cargo/config.toml_docs.md**
  - Checksum: `6287fd20219172c1c585aaa93180278a1f2f261d48f63396ac8cd710302bfa1b`
  - Size: 1,035 bytes

- **.cargo/config.toml_kw.md**
  - Checksum: `875743092092cfa0493f266b6e6ce46060ebeb4e072ca50e92096055f9caba5c`
  - Size: 60 bytes

- **.cargo/doc.md**
  - Checksum: `0c1158eb76dcd0d29545082644fc686fe0eed6bbdaf27ddfdbe5c064e0c21e03`
  - Size: 175 bytes

- **.cargo/index.md**
  - Checksum: `fa482b9072871a40e72c80576defc8df9c1c7d271012dca20b00e1a40107bf6e`
  - Size: 185 bytes

- **.cargo/sub.md**
  - Checksum: `3d930099ff4093c3e5356540cd3ed8ed439594011b410baa5e739d0ec34a6e5f`
  - Size: 110 bytes

- **.github/ISSUE_TEMPLATE/bug-report.yml_docs.md**
  - Checksum: `f8c3a3f16bac6990f12e5b679ef888de2d9944c3d674c240d698776e956ffc6a`
  - Size: 4,270 bytes

- **.github/ISSUE_TEMPLATE/bug-report.yml_kw.md**
  - Checksum: `e845be98f128f1ff794c8320a49fe0d545b0000354665eb3f64ae96a09bf5e8e`
  - Size: 441 bytes

- **.github/ISSUE_TEMPLATE/config.yml_docs.md**
  - Checksum: `b0c9ebf0d9b2df4ac74660c7dd06c2783e07fb30b54d35788887da5d465eb746`
  - Size: 1,437 bytes

- **.github/ISSUE_TEMPLATE/config.yml_kw.md**
  - Checksum: `4c2db0d2a4e93967fc67a1ff41bd5c61fe00ddc10ce9021eb802b8523cf03571`
  - Size: 242 bytes

- **.github/ISSUE_TEMPLATE/doc.md**
  - Checksum: `03ed13e70c2e4ed2f1e7fed729fe42c1ef5bf7337039c19b27a4d4f2cf6fda2b`
  - Size: 232 bytes

- **.github/ISSUE_TEMPLATE/index.md**
  - Checksum: `12b7f9e4dfa96dc1eaecd908143d109e3806153bca121d18e210acf4a8bfd281`
  - Size: 310 bytes

- **.github/ISSUE_TEMPLATE/sub.md**
  - Checksum: `6c7ce8d7106e81bf6e87ee4c1f7933c4f9237aaee61549aeafa3adb0774e745b`
  - Size: 142 bytes

- **.github/dependabot.yml_docs.md**
  - Checksum: `b5192bbc2efb47417531ab019e597705ab40c037335cb52355c965bdce30cef6`
  - Size: 1,417 bytes

- **.github/dependabot.yml_kw.md**
  - Checksum: `4fff2083984daf2b40001dd8e5327356a9336ea60ac6c14ec235db19c88a79c6`
  - Size: 64 bytes

- **.github/doc.md**
  - Checksum: `5c5d925b9a52380e1223022f87a330c1b5024057098a5b59cd49d2022d0bce63`
  - Size: 450 bytes

- **.github/index.md**
  - Checksum: `473013d4e90dbb938cf7dbc551e9ec5dc5fce6392cc26dc547b3f3686e75d433`
  - Size: 296 bytes

- **.github/sub.md**
  - Checksum: `cdf65f4b80af9209a543ac98259a7237157e06e64f7edcfce6e3fc5c29262418`
  - Size: 111 bytes

- **.github/workflows/ci.yml_docs.md**
  - Checksum: `ab24ae8a332ab230e7c48f6ea7a6e3c98199d2e01f1576be5ba668c39be03f6c`
  - Size: 2,225 bytes

- **.github/workflows/ci.yml_kw.md**
  - Checksum: `4967b31aef303193d62e00381ced99f8dad0c24262cdae5ffe24e159463340ba`
  - Size: 66 bytes

- **.github/workflows/doc.md**
  - Checksum: `dfdfb1947c2bfbaf39906298ff4820d6ee8e9833f78fbe65e502225ba17b244c`
  - Size: 204 bytes

... and 170 more files

---

## Recommendations

- ⚠️ Fix broken links to ensure proper navigation
- ✓ Regularly update documentation as code changes
- ✓ Review and enhance keyword extraction

---

# End of Verification Report
