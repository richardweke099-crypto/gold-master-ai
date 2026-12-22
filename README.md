name: Build GOLD MASTER AI APK

on:
  workflow_dispatch:
  push:
    branches: [main]

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Extract project ZIP
        run: |
          unzip -o gold_master_ai_android_phone_apk_build.zip -d extracted
          cp -a extracted/. .

      - name: Set up Java
        uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: '17'

      - name: Set up Gradle
        uses: gradle/actions/setup-gradle@v4
        with:
          gradle-version: '8.9'

      - name: Locate Android project
        run: |
          echo "Searching for Gradle project files"
          find . -type f \( -name "settings.gradle" -o -name "settings.gradle.kts" -o -name "build.gradle" -o -name "build.gradle.kts" \)
          echo "Search complete"

      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: gold-master-ai-debug-apk
          path: app/build/outputs/apk/debug/app-debug.apk
