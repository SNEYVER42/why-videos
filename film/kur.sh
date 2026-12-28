for i in 1 2 3 4 5; do sudo timeout 120 sh -c 'apt-get update -qq && apt-get install -y -qq libxkbcommon0 libsm6 libice6 libxi6 libxrender1 libxfixes3 libxxf86vm1 libgl1 libegl1' >/dev/null && break; sleep $((i*15)); done
for i in 1 2 3 4 5; do pip install -q --retries 8 bpy==5.3.1 numpy pillow scipy scikit-image && python3 -c 'import bpy' && exit 0; sleep $((i*20)); done
exit 1
