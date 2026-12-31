# Corrections to the working copies

Read the left column relative to the repository root at `47add2a`. Read the right column relative to [assets](assets/). All originals remain in place. Never run the swap a second time.

I checked each Git blob and SHA-256 against the baseline. The image measurements are mean greyscale values for pixels with alpha at least 128, on a scale of 0 to 255. Every icon size passed. File identified three PNGs with JPEG extensions. Two-phase moves preserved the image bytes. Git displays swapped pairs as modifications.

| Historical path | Corrected path | Pixel check | SHA-256 | Git blob |
|---|---|---|---|---|
| `M0DUL0_Favicons/M0DUL0-Logo-Black-Transparent.ico` | `M0DUL0_Favicons/M0DUL0-Logo-White-Transparent.ico` | 16w 253.1, 32w 253.3, 48w 253.4 | `45798fd7d02958e6435323c06f1b4c32648aea95495386d7a659414269d43a8e` | `9ae20541628e26e1407e8eae98794975ec9be741` |
| `M0DUL0_Standard/M0DUL0-Logo-Black-Transparent.png` | `M0DUL0_Standard/M0DUL0-Logo-White-Transparent.png` | 300w 253.6 | `503e66491ff8d33797b6f88bb5f67fad57ef7dc6d19f3e8876edd8592b6e8a5d` | `c9de30ad56db4762242d33c06df9e374f3a8e4f2` |
| `M0DUL0_WebPs/M0DUL0-Logo-Black-Transparent.webp` | `M0DUL0_WebPs/M0DUL0-Logo-White-Transparent.webp` | 300w 253.5 | `dd2ead2a3561eb76131db3175c49c907a1d15adc92a6b77585d0404618201e8e` | `ee7988be33f2411757cece84f42039653b420866` |
| `MHHC_Favicons/MHHC_Logo_Black_Transparent.ico` | `MHHC_Favicons/MHHC_Logo_White_Transparent.ico` | 16w 253.9, 32w 253.6, 48w 253.9 | `26397b323de0271a80b002b18f96044e419b0311a5aa77434a7b3709d042d118` | `9af2221bec5a301b9757dff1acb27b8f4e766b22` |
| `MHHC_Favicons/MHHC_Logo_White_Transparent.ico` | `MHHC_Favicons/MHHC_Logo_Black_Transparent.ico` | 16w 0.6, 32w 0.5, 48w 0.4 | `7ad57cdbb7e3e0003215805c2cd5929f8fc45cec8d1d07983993aeb4b9d3493a` | `e2e5ee89342d0d0e10d134ca4c550bb688b4fbc6` |
| `MHHC_Standard/MHHC_Banner_Logo.jpg` | `MHHC_Standard/MHHC_Banner_Logo.png` | PNG signature | `759ac89542e1e16b5e52b95abfcbde05a9fb66199759ff2bb627274d6fdaae3c` | `9934861854137d17811bba0185d50d5e2f2f7573` |
| `MHHC_Standard/MHHC_Banner_Logo_Black_Transparent.png` | `MHHC_Standard/MHHC_Banner_Logo_White_Transparent.png` | 2000w 220.9 | `c79fdcea11f8a3fbf5f6e53ff23644bab2b4e9f2d9109d28b100a0409f3dcaa1` | `5ef61ef0bf6ad64879402e01eab83d579d138eb6` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular_Black_Transparent.png` | `MHHC_Standard/MHHC_Banner_Logo_Regular_White_Transparent.png` | 2000w 221.4 | `5e3585d305560667ea1da27c67a9bd453e90e6bfb19e348897072c3340fc1c4b` | `da240d8a012c679dc874ba3f00356f8f2729e49e` |
| `MHHC_Standard/MHHC_Banner_Logo_White_Transparent.png` | `MHHC_Standard/MHHC_Banner_Logo_Black_Transparent.png` | 2000w 28.5 | `f1311f070f6be7ebd80b7e60d30fb903f8ac35893a50121e2dc392d089e6dcef` | `fbd52f3301f57fe1d9ee52da22683a0d5a848c61` |
| `MHHC_Standard/MHHC_Logo_Black.jpg` | `MHHC_Standard/MHHC_Logo_Black.png` | PNG signature | `5c6070bc84fc4aaa9cf24c98c6cd34e4750673beb98f51faac74f3a050bc6e9f` | `0430b769ca9833c70f255902d7061bff8383af7e` |
| `MHHC_Standard/MHHC_Logo_Black_Transparent.png` | `MHHC_Standard/MHHC_Logo_White_Transparent.png` | 2048w 253.4 | `50bdf45164853ac474b0348c40ec786d9f679a963f65b26ba5562053945a7127` | `5f3d66f6c3ba49452c2a8063f99166695607b058` |
| `MHHC_Standard/MHHC_Logo_White.jpg` | `MHHC_Standard/MHHC_Logo_White.png` | PNG signature | `5ff55bdf899423d93e499582d7d9722d0f8a22404a03d37dabd2e508bab5d23c` | `5d2299873dfd9a521bb9be3da27da83e28216da3` |
| `MHHC_Standard/MHHC_Logo_White_Transparent.png` | `MHHC_Standard/MHHC_Logo_Black_Transparent.png` | 2048w 0.6 | `93ddcbc9b49fb3be73ea42cdef8a82355e42375d0688d4b51ca2c4b83796602b` | `08896d80da77ff9f8fe64446cd7cb50ba75fc61f` |
| `MHHC_Stickers/MHHC_Banner_Logo_White_Transparent.png` | `MHHC_Stickers/MHHC_Banner_Logo_Black_Transparent.png` | 2000w 28.5 | `f1311f070f6be7ebd80b7e60d30fb903f8ac35893a50121e2dc392d089e6dcef` | `fbd52f3301f57fe1d9ee52da22683a0d5a848c61` |
| `MHHC_Stickers/MHHC_Logo_White_Transparent.png` | `MHHC_Stickers/MHHC_Logo_Black_Transparent.png` | 2048w 0.6 | `93ddcbc9b49fb3be73ea42cdef8a82355e42375d0688d4b51ca2c4b83796602b` | `08896d80da77ff9f8fe64446cd7cb50ba75fc61f` |
| `MHHC_WebPs/MHHC_Banner_Logo_Black_Transparent.webp` | `MHHC_WebPs/MHHC_Banner_Logo_White_Transparent.webp` | 2000w 220.9 | `07ed249885d21115a82293e24444460ac0637f03a491fd0eb85c6f95599d6089` | `006d4ca27310c3c69764a7615f92da7c816c9a55` |
| `MHHC_WebPs/MHHC_Banner_Logo_White_Transparent.webp` | `MHHC_WebPs/MHHC_Banner_Logo_Black_Transparent.webp` | 2000w 28.5 | `bfa5029ac5dab4cbb7f68ea85cb3f215130dccd1da056d322fa65e0cab3f07e9` | `0ab387dc921adf7c4146c4a73d8b11e009cf0ef2` |
| `MHHC_WebPs/MHHC_Logo_Black_Transparent.webp` | `MHHC_WebPs/MHHC_Logo_White_Transparent.webp` | 2048w 253.3 | `5729328d2589c96b6029b098ece139f734ddea127ecd73a33f3858fd0623e2aa` | `0301fbda607b86c247e6f44aa91b0e68ccba9c83` |
| `MHHC_WebPs/MHHC_Logo_White_Transparent.webp` | `MHHC_WebPs/MHHC_Logo_Black_Transparent.webp` | 2048w 0.8 | `8e259c778d67527a61bfbf02d94af23072974b38628309a1c6e4fd81e7778cbd` | `835659ccfa1f03f04f0e85b523e854c448dffbc6` |

## Sticker ZIP

Integrity passed. All 12 payloads are unchanged. All four PNGs match the corrected loose files.

| Historical entry | Corrected entry |
|---|---|
| `MHHC_Stickers/MHHC_Banner_Logo_White_Transparent.png` | `MHHC_Stickers/MHHC_Banner_Logo_Black_Transparent.png` |
| `__MACOSX/MHHC_Stickers/._MHHC_Banner_Logo_White_Transparent.png` | `__MACOSX/MHHC_Stickers/._MHHC_Banner_Logo_Black_Transparent.png` |
| `MHHC_Stickers/MHHC_Logo_White_Transparent.png` | `MHHC_Stickers/MHHC_Logo_Black_Transparent.png` |
| `__MACOSX/MHHC_Stickers/._MHHC_Logo_White_Transparent.png` | `__MACOSX/MHHC_Stickers/._MHHC_Logo_Black_Transparent.png` |

## Links and historical labels

The official horizontal logo is `Revised_MHHC_Banner_*`. Every `MHHC_Banner_Logo_*` is legacy. The opaque black and white stacked files and solid banner files still describe their backgrounds.

External links still reach the original files. Replacing the root collection with these copies would break GitHub links on main, including `https://raw.githubusercontent.com/Malaysia-Hardware-Hacking-Community/Media-Kit/main/<old-path>`. A swapped name would show the opposite colour. Links pinned to the baseline commit retain their meaning.

I searched all 1,517 tracked files and filenames of org-website at `d4fa87395eed02effa80810a64bf5bfaa7930d1f`. No source refers to a renamed path or basename. The repository name appears in .gitignore line 124 and the disabled-repository fixture in tests/updates.spec.ts lines 26 and 51. Raw GitHub links point elsewhere. Layout.astro uses the site's local Regular file. Footer.astro uses src/assets/banner.webp, identical to the revised white WebP. The site's own Regular and Inverted copies need no updates.

Historical .DS_Store files contain both old M0DUL0 Black filenames, both sticker White filenames, and the four swapped WebP names. These metadata files remain in the baseline only.
