#!/usr/bin/env bash
set -euo pipefail

root=$(cd -- "$(dirname -- "$0")/.." && pwd)
sdk=${ANDROID_HOME:?Set ANDROID_HOME to the installed Android SDK}
: "${JAVA_HOME:?Set JAVA_HOME to the Temurin 21 JDK}"
build_tools="$sdk/build-tools/35.0.0"
platform="$sdk/platforms/android-34/android.jar"
source="$root/app/src/com/debloat/adbaccess"

if (( $# != 1 )); then
  echo "Usage: bash app/build-development.sh NEW_OUTPUT_DIRECTORY" >&2
  exit 2
fi

# Require a new directory and refuse any output within the repository.
out=$(python3 -c 'import pathlib, sys; print(pathlib.Path(sys.argv[1]).resolve())' "$1")
case "$out/" in "$root/"*) echo "Output must be outside the checkout" >&2; exit 2 ;; esac
mkdir -- "$out"
mkdir "$out/classes" "$out/dex" "$out/tests" "$out/artifacts"
artifacts="$out/artifacts"
export JAVA_HOME
export PATH="$JAVA_HOME/bin:$PATH"

javac --release 8 -d "$out/tests" "$source/PortProbe.java" "$root/app/tests/PortProbeTest.java"
java -cp "$out/tests" com.debloat.adbaccess.PortProbeTest

javac --release 8 -classpath "$platform" -d "$out/classes" \
  "$source/MainActivity.java" "$source/PortProbe.java"
mapfile -d '' classes < <(find "$out/classes" -name '*.class' -print0)
"$build_tools/d8" --lib "$platform" --min-api 21 --output "$out/dex" "${classes[@]}"
"$build_tools/aapt2" link -I "$platform" --manifest "$root/app/AndroidManifest.xml" \
  -o "$out/unaligned.apk"
jar uf "$out/unaligned.apk" -C "$out/dex" classes.dex
"$build_tools/zipalign" -f 4 "$out/unaligned.apk" "$out/aligned.apk"

# Disposable development signer. It is intentionally distinct from the historical signer.
keytool -genkeypair -noprompt -keystore "$out/development.jks" -alias development \
  -keyalg RSA -keysize 2048 -validity 365 -storepass android -keypass android \
  -dname 'CN=EnableGreyedADB CI Development'
apk="$artifacts/EnableGreyedADB-development.apk"
"$build_tools/apksigner" sign --ks "$out/development.jks" --ks-key-alias development \
  --ks-pass pass:android --key-pass pass:android --out "$apk" "$out/aligned.apk"
"$build_tools/apksigner" verify --min-sdk-version 21 --verbose --print-certs "$apk" \
  | tee "$artifacts/signature.txt"
"$sdk/cmdline-tools/latest/bin/apkanalyzer" manifest print "$apk" \
  > "$artifacts/AndroidManifest.xml"
python3 "$root/app/tests/check_package.py" "$artifacts/AndroidManifest.xml" "$source"

{
  echo "source_commit=$(git -C "$root" rev-parse HEAD)"
  echo "source_tree=$(git -C "$root" rev-parse HEAD^{tree})"
  echo "android_platform=34"
  echo "android_build_tools=35.0.0"
  java -version 2>&1
} > "$artifacts/build-metadata.txt"
(cd "$artifacts" && sha256sum EnableGreyedADB-development.apk > SHA256SUMS)
cat "$artifacts/build-metadata.txt" "$artifacts/SHA256SUMS"
