import unreal
from collections import Counter
reg=unreal.AssetRegistryHelpers.get_asset_registry()
for root in ['/Game/MedievalDungeon','/Game/TA_Sample_Statue','/Game/Dungeon','/Game/Gothic_Environment']:
    assets=reg.get_assets_by_path(unreal.Name(root), recursive=True, include_only_on_disk_assets=False)
    ctr=Counter(); biggest=[]; errors=0; total=0
    for a in assets:
        try:
            cls=str(a.asset_class_path.asset_name)
        except Exception:
            cls=''
        if cls!='Texture2D':
            continue
        total+=1
        obj=a.get_asset()
        try:
            x=int(obj.blueprint_get_size_x())
            y=int(obj.blueprint_get_size_y())
        except Exception:
            try:
                x=int(obj.get_size_x()); y=int(obj.get_size_y())
            except Exception:
                errors+=1; continue
        ctr[(x,y)]+=1
        biggest.append((x*y,x,y,str(a.package_name)))
    biggest.sort(reverse=True)
    print(root,'textures',total,'errors',errors,'rescounts',sorted(ctr.items(), key=lambda z:-z[0][0]*z[0][1])[:12])
    print(' biggest',biggest[:8])
