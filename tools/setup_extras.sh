#!/usr/bin/env bash
# AI voice cleaning (DeepFilterNet) + smooth slow motion (RIFE, CPU via Vulkan llvmpipe).
# Run once per cloud session: bash tools/setup_extras.sh
set -e
mkdir -p /opt/tools
if ! command -v deep-filter >/dev/null; then
  curl -sL -o /opt/tools/deep-filter https://github.com/Rikorose/DeepFilterNet/releases/download/v0.5.6/deep-filter-0.5.6-x86_64-unknown-linux-musl
  chmod +x /opt/tools/deep-filter && ln -sf /opt/tools/deep-filter /usr/local/bin/deep-filter
fi
if ! command -v rife-ncnn-vulkan >/dev/null; then
  apt-get install -y -q mesa-vulkan-drivers libvulkan1 >/dev/null 2>&1 || { apt-get update -q >/dev/null && apt-get install -y -q mesa-vulkan-drivers libvulkan1 >/dev/null; }
  cd /opt/tools && curl -sL -o rife.zip https://github.com/nihui/rife-ncnn-vulkan/releases/download/20221029/rife-ncnn-vulkan-20221029-ubuntu.zip
  unzip -q -o rife.zip && rm rife.zip
  chmod +x /opt/tools/rife-ncnn-vulkan-20221029-ubuntu/rife-ncnn-vulkan
  ln -sf /opt/tools/rife-ncnn-vulkan-20221029-ubuntu/rife-ncnn-vulkan /usr/local/bin/rife-ncnn-vulkan
fi
echo "deep-filter + rife-ncnn-vulkan ready"
