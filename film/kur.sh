for i in 1 2 3 4; do sudo timeout 90 sh -c 'apt-get update -qq && apt-get install -y -qq libxkbcommon0 libsm6 libice6 libxi6 libxrender1 libxfixes3 libxxf86vm1 libgl1 libegl1' >/dev/null && break; done
pip install -q bpy==5.3.1 numpy pillow
