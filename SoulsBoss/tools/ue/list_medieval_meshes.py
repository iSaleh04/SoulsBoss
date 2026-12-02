import unreal
reg=unreal.AssetRegistryHelpers.get_asset_registry()
for root in ['/Game/MedievalDungeon/Meshes/Architecture','/Game/MedievalDungeon/Meshes/Props','/Game/TA_Sample_Statue/Models']:
    assets=reg.get_assets_by_path(unreal.Name(root), recursive=True, include_only_on_disk_assets=False)
    rows=[]
    for a in assets:
        try: cls=str(a.asset_class_path.asset_name)
        except Exception: cls=''
        if cls!='StaticMesh': continue
        sm=a.get_asset()
        try:
            bb=sm.get_bounding_box()
            ext=bb.max-bb.min
            size=(round(ext.x,1),round(ext.y,1),round(ext.z,1))
        except Exception as e: size=('?',)*3
        rows.append((str(a.asset_name),size,str(a.package_name)))
    print('\n##',root,len(rows))
    for name,size,path in sorted(rows): print(name,size,path)
