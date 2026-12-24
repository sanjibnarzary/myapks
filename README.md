# Narzary Android Applications

This repository contains Android APK releases for the applications published at [narzary.com/products](https://www.narzary.com/products).

## Applications

| Application | Description | Direct download | SHA-256 checksum |
|---|---|---|---|
| [FieldCam: GPS Camera](https://www.narzary.com/products/fieldcam) | Captures photos and videos with GPS coordinates, address, date, time, and a map preview. | [fieldcam.apk](https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/fieldcam.apk) | `8a76d0ff3fb6997c77f08936a5f85cfd131420ca354f5810f25776052fdc675b` |
| [FluidClean: Clean your device](https://www.narzary.com/products/fluidclean) | Cleans device storage and provides tools for easy device maintenance and control. | [fluidclean.apk](https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/fluidclean.apk) | `a10b23f5ea8f37e3f71450905cb1b07c7cdc9d85cc9c02cc3139cc180fc606fb` |
| [InBrief](https://inbrief.news) | Concise, curated news summaries with category feeds, search, bookmarking, and dark mode. | [inbrief.apk](https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/inbrief.apk) | `6ff1dac5faed925558c7eb923fb2f6b324a705bb74cab7772ee159cf25406830` |
| [Kidz Learn & Draw](https://www.narzary.com/products/kids-draw) | Tracing, shape drawing, coloring, and learning games with offline parent progress tracking. | [kidzdraw.apk](https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/kidzdraw.apk) | `39719edf3818e83f633e9bb38ef9e6aba0397477d013b59aea2a344fce75698a` |
| [PetPal Assistant](https://www.narzary.com/products/petpal) | An animated virtual pet that floats over apps with task rewards, motivational quotes, voice interaction, and wellness reminders. | [petpal.apk](https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/petpal.apk) | `714a05a69303becb3e6f580c3e59678c027db8fb6d1da69fba1bbf991ffe61b5` |
| [QuoteCraft: Quotes & Stories](https://www.narzary.com/products/quotecraft) | Creates quote graphics, posters, and animated multi-screen video stories with photo, canvas, and music tools. | [quotecraft.apk](https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/quotecraft.apk) | `3ac169245c459152fe38b2b09e15f20d87597c28efd4d58e8517ffd199a78979` |
| [Narzary Scan: Doc, ID Card & Book Scanner](https://www.narzary.com/products/scanflow) | Document capture, edge cleanup, on-device OCR, PDF viewing, and protected scan storage. | [scanflow.apk](https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/scanflow.apk) | `cb4d27de6e3413bdfc1e18f80ed52d33454b53a70d5a553c30bea8e8a4ba21b0` |
| [TrueSeal: Sign and Verify Documents](https://www.narzary.com/products/trueseal) | Signs and verifies documents with cryptographic techniques to establish authenticity and integrity. | [trueseal.apk](https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/trueseal.apk) | `b2279f28f7d05324ebca85dff059bdb6a06f15a40c10ba4aa095c5d491cffa2b` |
| [UniView: Universal document viewer](https://www.narzary.com/products/uniview) | Opens and manages documents in a universal, easy-to-use Android viewer. | [uniview.apk](https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/uniview.apk) | `8d9af954314ac415cd3223e2cc5b2c4bd7688672c6647578350253625f7b2038` |
## Checksum Verification

Always compare the calculated checksum with the exact SHA-256 value in the table above. The hashes must match completely. A mismatch means the file may be corrupted or altered; do not install it.

### macOS

```sh
curl -L -O https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/fieldcam.apk
shasum -a 256 fieldcam.apk
```

### Linux

```sh
curl -L -O https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/fieldcam.apk
sha256sum fieldcam.apk
```

### Windows PowerShell

```powershell
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/sanjibnarzary/myapks/main/dl/fieldcam.apk" -OutFile "fieldcam.apk"
Get-FileHash -Algorithm SHA256 .\fieldcam.apk
```

Replace `fieldcam.apk` and its URL with the filename you downloaded. On macOS and Linux, `curl -L -O` uses the filename from the final download URL.

## Installation

1. Download an APK from the table above.
2. Verify its SHA-256 checksum using the instructions for your operating system.
3. Transfer the APK to an Android device if needed.
4. Enable installation from the appropriate app or browser in Android settings.
5. Open the APK and complete the Android installation prompt.

## Security Notice

APK files should be downloaded only from this repository or the application's official Google Play listing. Verify the SHA-256 checksum before installation, and do not install an APK whose checksum does not match.
