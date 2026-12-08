[app]
title = Tools Bag
package.name = toolsbag
package.domain = org.tamasteda
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3==3.11.10,hostpython3==3.11.10,kivy
orientation = portrait
fullscreen = 0
android.api = 33
android.minapi = 21
android.build_tools_version = 34.0.0
android.ndk = 25b
android.accept_sdk_license = True
android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,MANAGE_EXTERNAL_STORAGE

[buildozer]
log_level = 2
warn_on_root = 1
