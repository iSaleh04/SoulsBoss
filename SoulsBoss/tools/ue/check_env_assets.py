import unreal

paths=['/Game/MedievalDungeon','/Game/TA_Sample_Statue','/Game/Dungeon','/Game/Gothic_Environment','/Game/SoulsBoss']
reg=unreal.AssetRegistryHelpers.get_asset_registry()
for path in paths:
    assets=reg.get_assets_by_path(unreal.Name(path), recursive=True, include_only_on_disk_assets=False)
    counts={}
    for a in assets:
        try:
            c=str(a.asset_class_path.asset_name)
        except Exception:
            c=str(getattr(a,'asset_class','?'))
        counts[c]=counts.get(c,0)+1
    print(path, 'count=', len(assets), 'classes=', sorted(counts.items(), key=lambda x:(-x[1],x[0]))[:12])
    if assets:
        a=assets[0]
        attrs=[x for x in dir(a) if not x.startswith('_')]
        print(' attrs=', attrs)
        vals=[]
        for attr in ['package_name','asset_name','object_path','soft_object_path']:
            try: vals.append((attr,str(getattr(a,attr))))
            except Exception as e: vals.append((attr,'ERR'))
        print(' vals=', vals)
