# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],                     # 这里放 .dll 等二进制文件，没有则留空
    datas=[('data', 'data')],        # 将 data 文件夹整体打包进 exe
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,                      # 包含所有二进制依赖
    a.zipfiles,
    a.datas,                         # 包含数据文件
    [],
    name='MCI',                      # 输出的 exe 名称
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,                   # 无控制台窗口
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='./resources/mci.ico',      # 设置图标（请确保路径正确）
)