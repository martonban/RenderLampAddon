# RenderLampAddon
This is the offical RenderLamp addon for blender 


# Development
```
.\.venv\Scripts\Activate.ps1
pip install fake-bpy-module
```

```
mklink /d "C:\Users\<UserName>\AppData\Roaming\Blender Foundation\Blender\5.0\extensions\user_default\RenderLampAddon" "C:\ClonedProjects\RenderLampAddon"
```

Blender
Preferences.. -> Add-ons 
Check RenderLamp Addon

During the development hit ```F3``` then search ```Reload Scripts```