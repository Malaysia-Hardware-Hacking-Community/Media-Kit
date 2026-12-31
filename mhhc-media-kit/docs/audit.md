# Baseline audit

The Git tree at `47add2aadd572b19555524a253faded3925a76bb` contains 53 files. All original paths remain unchanged one level above this directory. Current paths refer to the isolated kit. Hashes identify the original bytes, including the historical ZIP. The proposed names below describe the artwork and do not imply a change to source files.

## Findings

- No vector logo master exists at baseline. The site's simplified favicon is separate. The official horizontal artwork is `Revised_MHHC_Banner_*`. It omits MHHC® below the globe. All `MHHC_Banner_Logo_*` files are legacy.
- Historically, the colour word on transparent MHHC and M0DUL0 files named the intended background. Revised banners already named the artwork. Solid files such as the white JPEG banner, the black and white stacked solids and the black M0DUL0 JPEG still name the background. The mark contains translucent dark grey or light grey pixels.
- Three historical JPEG names contain PNG data, the generic banner and the black and white solid stacked logos. File 5.48 and Pillow agree. The ICOs each have 16, 32 and 48 pixel images.
- The blank page is 2131 × 5962 pt. The v2 page is 2130.75 × 5961.75 pt with raster artwork at 42 to 69 ppi. The LinkedIn image is 2000 × 600, compared with the Page cover specification of 1512 × 256.
- MISSING – decision needed. Recommend removal of the five tracked .DS_Store files. Decide whether to keep the duplicate sticker ZIP. Both remain in the original tree.

## Files

Artwork uses visible pixels. Light and dark describe intended backgrounds. Sizes are pixels unless marked mm.

| Historical path | Current path | Format | Size | Mode | Transparency | Artwork | Background | Status | SHA-256 |
|---|---|---|---|---|---|---|---|---|---|
| `.DS_Store` | `../.DS_Store` | Apple metadata | — | — | — | — | — | original | `9979e61d921514ed90e6c4be6a94dcecaa2c33a78053a5e2c73a8c57d93404b0` |
| `Linkedin_Banner.png` | `assets/Linkedin_Banner.png` | PNG | 2000 × 600 | RGB | no | black | white | original | `d06ce2c14a44dd623a4b13c6b65915cce29c8169f43dd50b362bef488f561fbf` |
| `M0DUL0_Favicons/M0DUL0-Logo-Black-Transparent.ico` | `assets/M0DUL0_Favicons/M0DUL0-Logo-Black-Transparent.ico` | ICO | 16, 32, 48 square | RGBA | yes | white | dark | original | `45798fd7d02958e6435323c06f1b4c32648aea95495386d7a659414269d43a8e` |
| `M0DUL0_Favicons/M0DUL0-Logo-Transparent.ico` | `assets/M0DUL0_Favicons/M0DUL0-Logo-Transparent.ico` | ICO | 16, 32, 48 square | RGBA | yes | black | light | original | `1ff4530fc636c0fc3ef4102ff9a388d4d7e1c8d2dfec4bf992f4f477d1213f7a` |
| `M0DUL0_Standard/.DS_Store` | `../M0DUL0_Standard/.DS_Store` | Apple metadata | — | — | — | — | — | original | `0706efc01fc71a1a2828e75d7e265c28d112f0854d6768c05b91d80a53ad34cc` |
| `M0DUL0_Standard/M0DUL0-Logo-Black-Transparent.png` | `assets/M0DUL0_Standard/M0DUL0-Logo-Black-Transparent.png` | PNG | 300 × 300 | RGBA | yes | white | dark | original | `503e66491ff8d33797b6f88bb5f67fad57ef7dc6d19f3e8876edd8592b6e8a5d` |
| `M0DUL0_Standard/M0DUL0-Logo-Black.jpg` | `assets/M0DUL0_Standard/M0DUL0-Logo-Black.jpg` | JPEG | 300 × 300 | RGB | no | white | black | original | `995e013725f786a244b9c425179776935832c7b6ef2a4489c1f73b14a651f13f` |
| `M0DUL0_Standard/M0DUL0-Logo-Transparent.png` | `assets/M0DUL0_Standard/M0DUL0-Logo-Transparent.png` | PNG | 300 × 300 | RGBA | yes | black | light | original | `fc5bbf3ba058901a38654d25a1b909eabb89d1b7b6f8faa1e6616b8977078eb8` |
| `M0DUL0_Standard/M0DUL0-Logo.jpg` | `assets/M0DUL0_Standard/M0DUL0-Logo.jpg` | JPEG | 300 × 300 | RGB | no | black | white | original | `021d39a68224d5c9f451711d7280e89affafb440fd18e6d654b8d77c0a45a05b` |
| `M0DUL0_WebPs/.DS_Store` | `../M0DUL0_WebPs/.DS_Store` | Apple metadata | — | — | — | — | — | original | `34c6360f69aff9e8e0c5baedfabdada5b540ee924fd3d406b2e37c750284cc48` |
| `M0DUL0_WebPs/M0DUL0-Logo-Black-Transparent.webp` | `assets/M0DUL0_WebPs/M0DUL0-Logo-Black-Transparent.webp` | WEBP | 300 × 300 | RGBA | yes | white | dark | original | `dd2ead2a3561eb76131db3175c49c907a1d15adc92a6b77585d0404618201e8e` |
| `M0DUL0_WebPs/M0DUL0-Logo-Transparent.webp` | `assets/M0DUL0_WebPs/M0DUL0-Logo-Transparent.webp` | WEBP | 300 × 300 | RGBA | yes | black | light | original | `d4d7e0544b94466af7c307147694b5cfc82de684c30818170b4ec2bdfa303714` |
| `MHHC_Favicons/MHHC_Logo_Asset.ico` | `assets/MHHC_Favicons/MHHC_Logo_Asset.ico` | ICO | 16, 32, 48 square | RGBA | yes | dark grey | light | original | `69c296029c2b0ad5359f0ab2b8ea5abe221975b5aa9f1c5b376eb272ab31659c` |
| `MHHC_Favicons/MHHC_Logo_Asset_White.ico` | `assets/MHHC_Favicons/MHHC_Logo_Asset_White.ico` | ICO | 16, 32, 48 square | RGBA | yes | light grey | dark | original | `04d645701996c3b28651d65290ee5619f98d1ffd1362ae7dca747226f98e8c5a` |
| `MHHC_Favicons/MHHC_Logo_Black_Transparent.ico` | `assets/MHHC_Favicons/MHHC_Logo_Black_Transparent.ico` | ICO | 16, 32, 48 square | RGBA | yes | white | dark | original | `26397b323de0271a80b002b18f96044e419b0311a5aa77434a7b3709d042d118` |
| `MHHC_Favicons/MHHC_Logo_White_Transparent.ico` | `assets/MHHC_Favicons/MHHC_Logo_White_Transparent.ico` | ICO | 16, 32, 48 square | RGBA | yes | black | light | original | `7ad57cdbb7e3e0003215805c2cd5929f8fc45cec8d1d07983993aeb4b9d3493a` |
| `MHHC_Standard/MHHC_Banner_Logo.jpg` | `assets/MHHC_Standard/MHHC_Banner_Logo.jpg` | PNG | 2048 × 614 | RGB | no | black | white | legacy horizontal | `759ac89542e1e16b5e52b95abfcbde05a9fb66199759ff2bb627274d6fdaae3c` |
| `MHHC_Standard/MHHC_Banner_Logo_Black.jpg` | `assets/MHHC_Standard/MHHC_Banner_Logo_Black.jpg` | JPEG | 2000 × 600 | RGB | no | white | black | legacy horizontal | `bde08e7377d7d5628983534bbf7f672361e0b9c177f1a042c8c1fd50ec3d60b2` |
| `MHHC_Standard/MHHC_Banner_Logo_Black_Transparent.png` | `assets/MHHC_Standard/MHHC_Banner_Logo_Black_Transparent.png` | PNG | 2000 × 600 | RGBA | yes | white | dark | legacy horizontal | `c79fdcea11f8a3fbf5f6e53ff23644bab2b4e9f2d9109d28b100a0409f3dcaa1` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular.jpg` | `assets/MHHC_Standard/MHHC_Banner_Logo_Regular.jpg` | JPEG | 2000 × 600 | RGB | no | black | white | legacy horizontal | `e676a69c4d28a2ba4161ae0ea7c9ea5e62f4fb71eed5f29c88bcd60e5a7a7b7c` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular.png` | `assets/MHHC_Standard/MHHC_Banner_Logo_Regular.png` | PNG | 2000 × 600 | RGB | no | black | white | legacy horizontal | `a718110faa567c1856d670f395aa0c7533aa12ed9d066ff1abc9ed2ed71a2b89` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular_Black.jpg` | `assets/MHHC_Standard/MHHC_Banner_Logo_Regular_Black.jpg` | JPEG | 2000 × 600 | RGB | no | white | black | legacy horizontal | `a365a2d4beeca6f618b3932aaf861d028cbfd53d031a98d7c31b7c6e8d68b82d` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular_Black.png` | `assets/MHHC_Standard/MHHC_Banner_Logo_Regular_Black.png` | PNG | 2000 × 600 | RGBA | no | white | black | legacy horizontal | `875f58ca894047751dd950ad2df2412954abc405a65d3113bbe24373163afa31` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular_Black_Transparent.png` | `assets/MHHC_Standard/MHHC_Banner_Logo_Regular_Black_Transparent.png` | PNG | 2000 × 600 | RGBA | yes | white | dark | legacy horizontal | `5e3585d305560667ea1da27c67a9bd453e90e6bfb19e348897072c3340fc1c4b` |
| `MHHC_Standard/MHHC_Banner_Logo_White.jpg` | `assets/MHHC_Standard/MHHC_Banner_Logo_White.jpg` | JPEG | 2000 × 600 | RGB | no | black | white | legacy horizontal | `fcbf2d45967820eb48ee5d68f49dc0f8929752d08a0e45115b8a506685d2b4d3` |
| `MHHC_Standard/MHHC_Banner_Logo_White_Transparent.png` | `assets/MHHC_Standard/MHHC_Banner_Logo_White_Transparent.png` | PNG | 2000 × 600 | RGBA | yes | black | light | legacy horizontal | `f1311f070f6be7ebd80b7e60d30fb903f8ac35893a50121e2dc392d089e6dcef` |
| `MHHC_Standard/MHHC_Logo_Asset.png` | `assets/MHHC_Standard/MHHC_Logo_Asset.png` | PNG | 2000 × 2000 | RGBA | yes | dark grey | light | original | `6074655473529af368d67414d69a0dd57f785428f4e351424b98dc66ae66c5a4` |
| `MHHC_Standard/MHHC_Logo_Asset_White.png` | `assets/MHHC_Standard/MHHC_Logo_Asset_White.png` | PNG | 2000 × 2000 | RGBA | yes | light grey | dark | original | `507f4adc69fc0fcce46a70bf7aa06b05773535bd3f729d569790d196f5a2be8f` |
| `MHHC_Standard/MHHC_Logo_Black.jpg` | `assets/MHHC_Standard/MHHC_Logo_Black.jpg` | PNG | 2048 × 2048 | RGB | no | white | black | original | `5c6070bc84fc4aaa9cf24c98c6cd34e4750673beb98f51faac74f3a050bc6e9f` |
| `MHHC_Standard/MHHC_Logo_Black_Transparent.png` | `assets/MHHC_Standard/MHHC_Logo_Black_Transparent.png` | PNG | 2048 × 2048 | RGBA | yes | white | dark | original | `50bdf45164853ac474b0348c40ec786d9f679a963f65b26ba5562053945a7127` |
| `MHHC_Standard/MHHC_Logo_White.jpg` | `assets/MHHC_Standard/MHHC_Logo_White.jpg` | PNG | 2048 × 2048 | RGB | no | black | white | original | `5ff55bdf899423d93e499582d7d9722d0f8a22404a03d37dabd2e508bab5d23c` |
| `MHHC_Standard/MHHC_Logo_White_Transparent.png` | `assets/MHHC_Standard/MHHC_Logo_White_Transparent.png` | PNG | 2048 × 2048 | RGBA | yes | black | light | original | `93ddcbc9b49fb3be73ea42cdef8a82355e42375d0688d4b51ca2c4b83796602b` |
| `MHHC_Standard/Revised_MHHC_Banner_Black.png` | `assets/MHHC_Standard/Revised_MHHC_Banner_Black.png` | PNG | 2000 × 600 | RGBA | yes | black | light | official horizontal | `dab4e397c83526346360a61b044b6bd378a8bd896089c6c4a0022418759bd5f9` |
| `MHHC_Standard/Revised_MHHC_Banner_White.png` | `assets/MHHC_Standard/Revised_MHHC_Banner_White.png` | PNG | 2000 × 600 | RGBA | yes | white | dark | official horizontal | `46c0e3feed131b335848732557a6871b99d20de3892b1a49265252e7a941299f` |
| `MHHC_Standard/Roll_Up_76cm_W_x_200_cm_H_ MHHC_Bunting_Designv2.pdf` | `assets/MHHC_Standard/Roll_Up_76cm_W_x_200_cm_H_ MHHC_Bunting_Designv2.pdf` | PDF | 751.681 × 2103.173 mm | RGB images | yes | black | white | original | `d89ce1f0fe39fc190cf99ce06ed0fc0f2ba9d15d1c81d6b6bea14f3697382276` |
| `MHHC_Stickers.zip` | `assets/MHHC_Stickers.zip` | ZIP | — | — | — | — | — | original | `77fa84a8c419a8ecef77062f36c7a695df89689205603e133fd50e3dba168e5b` |
| `MHHC_Stickers/.DS_Store` | `../MHHC_Stickers/.DS_Store` | Apple metadata | — | — | — | — | — | original | `da8d0d90ef27fa0269c7a1f47b88ff459b36ea27fd415f6b929617deaa8c3897` |
| `MHHC_Stickers/MHHC_Banner_Logo_White_Transparent.png` | `assets/MHHC_Stickers/MHHC_Banner_Logo_White_Transparent.png` | PNG | 2000 × 600 | RGBA | yes | black | light | legacy horizontal | `f1311f070f6be7ebd80b7e60d30fb903f8ac35893a50121e2dc392d089e6dcef` |
| `MHHC_Stickers/MHHC_Logo_Asset.png` | `assets/MHHC_Stickers/MHHC_Logo_Asset.png` | PNG | 2000 × 2000 | RGBA | yes | dark grey | light | original | `6074655473529af368d67414d69a0dd57f785428f4e351424b98dc66ae66c5a4` |
| `MHHC_Stickers/MHHC_Logo_White_Transparent.png` | `assets/MHHC_Stickers/MHHC_Logo_White_Transparent.png` | PNG | 2048 × 2048 | RGBA | yes | black | light | original | `93ddcbc9b49fb3be73ea42cdef8a82355e42375d0688d4b51ca2c4b83796602b` |
| `MHHC_Stickers/Revised_MHHC_Banner_Black.png` | `assets/MHHC_Stickers/Revised_MHHC_Banner_Black.png` | PNG | 2000 × 600 | RGBA | yes | black | light | official horizontal | `dab4e397c83526346360a61b044b6bd378a8bd896089c6c4a0022418759bd5f9` |
| `MHHC_WebPs/.DS_Store` | `../MHHC_WebPs/.DS_Store` | Apple metadata | — | — | — | — | — | original | `f24f7729e3aa987949361353d111cc278f3f2477d0bad43d22e81a56bf249a45` |
| `MHHC_WebPs/MHHC_Banner_Logo_Black_Transparent.webp` | `assets/MHHC_WebPs/MHHC_Banner_Logo_Black_Transparent.webp` | WEBP | 2000 × 600 | RGBA | yes | white | dark | legacy horizontal | `07ed249885d21115a82293e24444460ac0637f03a491fd0eb85c6f95599d6089` |
| `MHHC_WebPs/MHHC_Banner_Logo_White_Transparent.webp` | `assets/MHHC_WebPs/MHHC_Banner_Logo_White_Transparent.webp` | WEBP | 2000 × 600 | RGBA | yes | black | light | legacy horizontal | `bfa5029ac5dab4cbb7f68ea85cb3f215130dccd1da056d322fa65e0cab3f07e9` |
| `MHHC_WebPs/MHHC_Logo_Asset.webp` | `assets/MHHC_WebPs/MHHC_Logo_Asset.webp` | WEBP | 2000 × 2000 | RGBA | yes | dark grey | light | original | `4955b60954f8a6ba15cb42e5c3f0c79bec77f5afd73b5653e704171d9011123f` |
| `MHHC_WebPs/MHHC_Logo_Asset_White.webp` | `assets/MHHC_WebPs/MHHC_Logo_Asset_White.webp` | WEBP | 2000 × 2000 | RGBA | yes | light grey | dark | original | `8092e518a59774c7473fc1544d4e88e2f48c3ab3b6113f560cfa0daa31e77530` |
| `MHHC_WebPs/MHHC_Logo_Black_Transparent.webp` | `assets/MHHC_WebPs/MHHC_Logo_Black_Transparent.webp` | WEBP | 2048 × 2048 | RGBA | yes | white | dark | original | `5729328d2589c96b6029b098ece139f734ddea127ecd73a33f3858fd0623e2aa` |
| `MHHC_WebPs/MHHC_Logo_White_Transparent.webp` | `assets/MHHC_WebPs/MHHC_Logo_White_Transparent.webp` | WEBP | 2048 × 2048 | RGBA | yes | black | light | original | `8e259c778d67527a61bfbf02d94af23072974b38628309a1c6e4fd81e7778cbd` |
| `MHHC_WebPs/Revised_MHHC_Banner_Black.webp` | `assets/MHHC_WebPs/Revised_MHHC_Banner_Black.webp` | WEBP | 2000 × 600 | RGBA | yes | black | light | official horizontal | `8ebc73ef912eddb4be9164ed71a72f4ee80073ae165f28ce7128c0847ea42b76` |
| `MHHC_WebPs/Revised_MHHC_Banner_White.webp` | `assets/MHHC_WebPs/Revised_MHHC_Banner_White.webp` | WEBP | 2000 × 600 | RGBA | yes | white | dark | official horizontal | `fca62ce5f7b7ee88ae5404579817168f13de424938f512d85ec52133a03b97bb` |
| `README.md` | `../README.md` | ASCII | — | — | — | — | — | original | `70a163f1febda699f2acf68052ad8dc3a0ef187b521dc5f087e8b9182017dfd4` |
| `Roll_Up_76cm_W_x_200_cm_H_ MHHC_Bunting_Design_BLANK.pdf` | `assets/Roll_Up_76cm_W_x_200_cm_H_ MHHC_Bunting_Design_BLANK.pdf` | PDF | 751.769 × 2103.261 mm | blank | no | none | white | original | `e89de6be564050ba49147623f1c41dbd1df6d5cf7de560638a3e217a90b8690c` |
| `malaysiahardwarehacking.png` | `assets/malaysiahardwarehacking.png` | PNG | 1000 × 1000 | RGBA | yes | dark grey | light | original | `851a6351a6f581925863f145777c26b0d238c59a3f430a8c77172662f95c2f56` |

## Proposed new name – existing file left unchanged

| Historical path | Proposed description or name |
|---|---|
| `.DS_Store` | `Recommend removal – decision needed` |
| `Linkedin_Banner.png` | `mhhc-logo-horizontal-black-on-white-2000w.png` |
| `M0DUL0_Favicons/M0DUL0-Logo-Black-Transparent.ico` | `mhhc-m0dul0-white-on-transparent-48w.ico` |
| `M0DUL0_Favicons/M0DUL0-Logo-Transparent.ico` | `mhhc-m0dul0-black-on-transparent-48w.ico` |
| `M0DUL0_Standard/.DS_Store` | `Recommend removal – decision needed` |
| `M0DUL0_Standard/M0DUL0-Logo-Black-Transparent.png` | `mhhc-m0dul0-white-on-transparent-300w.png` |
| `M0DUL0_Standard/M0DUL0-Logo-Black.jpg` | `mhhc-m0dul0-white-on-black-300w.jpg` |
| `M0DUL0_Standard/M0DUL0-Logo-Transparent.png` | `mhhc-m0dul0-black-on-transparent-300w.png` |
| `M0DUL0_Standard/M0DUL0-Logo.jpg` | `mhhc-m0dul0-black-on-white-300w.jpg` |
| `M0DUL0_WebPs/.DS_Store` | `Recommend removal – decision needed` |
| `M0DUL0_WebPs/M0DUL0-Logo-Black-Transparent.webp` | `mhhc-m0dul0-white-on-transparent-300w.webp` |
| `M0DUL0_WebPs/M0DUL0-Logo-Transparent.webp` | `mhhc-m0dul0-black-on-transparent-300w.webp` |
| `MHHC_Favicons/MHHC_Logo_Asset.ico` | `mhhc-mark-black-on-transparent-48w.ico` |
| `MHHC_Favicons/MHHC_Logo_Asset_White.ico` | `mhhc-mark-white-on-transparent-48w.ico` |
| `MHHC_Favicons/MHHC_Logo_Black_Transparent.ico` | `mhhc-logo-full-white-on-transparent-48w.ico` |
| `MHHC_Favicons/MHHC_Logo_White_Transparent.ico` | `mhhc-logo-full-black-on-transparent-48w.ico` |
| `MHHC_Standard/MHHC_Banner_Logo.jpg` | `legacy/mhhc-logo-horizontal-black-on-white-2048w.png` |
| `MHHC_Standard/MHHC_Banner_Logo_Black.jpg` | `legacy/mhhc-logo-horizontal-white-on-black-2000w.jpg` |
| `MHHC_Standard/MHHC_Banner_Logo_Black_Transparent.png` | `legacy/mhhc-logo-horizontal-white-on-transparent-2000w.png` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular.jpg` | `legacy/mhhc-logo-horizontal-inset-black-on-white-2000w.jpg` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular.png` | `legacy/mhhc-logo-horizontal-inset-black-on-white-2000w.png` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular_Black.jpg` | `legacy/mhhc-logo-horizontal-inset-white-on-black-2000w.jpg` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular_Black.png` | `legacy/mhhc-logo-horizontal-inset-white-on-black-2000w.png` |
| `MHHC_Standard/MHHC_Banner_Logo_Regular_Black_Transparent.png` | `legacy/mhhc-logo-horizontal-inset-white-on-transparent-2000w.png` |
| `MHHC_Standard/MHHC_Banner_Logo_White.jpg` | `legacy/mhhc-logo-horizontal-black-on-white-2000w.jpg` |
| `MHHC_Standard/MHHC_Banner_Logo_White_Transparent.png` | `legacy/mhhc-logo-horizontal-black-on-transparent-2000w.png` |
| `MHHC_Standard/MHHC_Logo_Asset.png` | `mhhc-mark-black-on-transparent-2000w.png` |
| `MHHC_Standard/MHHC_Logo_Asset_White.png` | `mhhc-mark-white-on-transparent-2000w.png` |
| `MHHC_Standard/MHHC_Logo_Black.jpg` | `mhhc-logo-full-white-on-black-2048w.png` |
| `MHHC_Standard/MHHC_Logo_Black_Transparent.png` | `mhhc-logo-full-white-on-transparent-2048w.png` |
| `MHHC_Standard/MHHC_Logo_White.jpg` | `mhhc-logo-full-black-on-white-2048w.png` |
| `MHHC_Standard/MHHC_Logo_White_Transparent.png` | `mhhc-logo-full-black-on-transparent-2048w.png` |
| `MHHC_Standard/Revised_MHHC_Banner_Black.png` | `mhhc-logo-horizontal-black-on-transparent-2000w.png` |
| `MHHC_Standard/Revised_MHHC_Banner_White.png` | `mhhc-logo-horizontal-white-on-transparent-2000w.png` |
| `MHHC_Standard/Roll_Up_76cm_W_x_200_cm_H_ MHHC_Bunting_Designv2.pdf` | `mhhc-rollup-v2-black-on-white.pdf` |
| `MHHC_Stickers.zip` | `mhhc-stickers.zip` |
| `MHHC_Stickers/.DS_Store` | `Recommend removal – decision needed` |
| `MHHC_Stickers/MHHC_Banner_Logo_White_Transparent.png` | `stickers/legacy/mhhc-logo-horizontal-black-on-transparent-2000w.png` |
| `MHHC_Stickers/MHHC_Logo_Asset.png` | `stickers/mhhc-mark-black-on-transparent-2000w.png` |
| `MHHC_Stickers/MHHC_Logo_White_Transparent.png` | `stickers/mhhc-logo-full-black-on-transparent-2048w.png` |
| `MHHC_Stickers/Revised_MHHC_Banner_Black.png` | `stickers/mhhc-logo-horizontal-black-on-transparent-2000w.png` |
| `MHHC_WebPs/.DS_Store` | `Recommend removal – decision needed` |
| `MHHC_WebPs/MHHC_Banner_Logo_Black_Transparent.webp` | `legacy/mhhc-logo-horizontal-white-on-transparent-2000w.webp` |
| `MHHC_WebPs/MHHC_Banner_Logo_White_Transparent.webp` | `legacy/mhhc-logo-horizontal-black-on-transparent-2000w.webp` |
| `MHHC_WebPs/MHHC_Logo_Asset.webp` | `mhhc-mark-black-on-transparent-2000w.webp` |
| `MHHC_WebPs/MHHC_Logo_Asset_White.webp` | `mhhc-mark-white-on-transparent-2000w.webp` |
| `MHHC_WebPs/MHHC_Logo_Black_Transparent.webp` | `mhhc-logo-full-white-on-transparent-2048w.webp` |
| `MHHC_WebPs/MHHC_Logo_White_Transparent.webp` | `mhhc-logo-full-black-on-transparent-2048w.webp` |
| `MHHC_WebPs/Revised_MHHC_Banner_Black.webp` | `mhhc-logo-horizontal-black-on-transparent-2000w.webp` |
| `MHHC_WebPs/Revised_MHHC_Banner_White.webp` | `mhhc-logo-horizontal-white-on-transparent-2000w.webp` |
| `README.md` | `README.md` |
| `Roll_Up_76cm_W_x_200_cm_H_ MHHC_Bunting_Design_BLANK.pdf` | `mhhc-rollup-2131x5962pt-blank.pdf` |
| `malaysiahardwarehacking.png` | `mhhc-qr-black-on-transparent-1000w.png` |
