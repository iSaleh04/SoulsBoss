import json
import math
import os
import re
import unreal

PACKS = {
    "Greystone": {
        "folder": "/Game/ParagonGreystone",
        "mesh": "/Game/ParagonGreystone/Characters/Heroes/Greystone/Meshes/Greystone",
    },
    "Kwang": {
        "folder": "/Game/ParagonKwang",
        "mesh": "/Game/ParagonKwang/Characters/Heroes/Kwang/Meshes/Kwang_GDC",
    },
    "Sevarog": {
        "folder": "/Game/ParagonSevarog",
        "mesh": "/Game/ParagonSevarog/Characters/Heroes/Sevarog/Meshes/Sevarog",
    },
    "Grux": {
        "folder": "/Game/ParagonGrux",
        "mesh": "/Game/ParagonGrux/Characters/Heroes/Grux/Meshes/Grux",
    },
}


def as_bool(value):
    if isinstance(value, bool):
        return value
    return str(value).strip().lower() in ("true", "1", "yes")


def tag_float(asset_data, name):
    try:
        return float(asset_data.get_tag_value(name))
    except Exception:
        return None


def angle_delta_degrees(a, b):
    return (a - b + 180.0) % 360.0 - 180.0


def root_motion_stats(asset):
    duration = float(asset.get_editor_property("sequence_length") or 0.0)
    if duration <= 0.0:
        return {"root_max_displacement_cm": 0.0, "root_end_displacement_cm": 0.0, "root_max_yaw_delta_degrees": 0.0}
    library = unreal.AnimationLibrary
    try:
        first = library.extract_root_track_transform(asset, 0.0)
        first_location = first.translation
        first_yaw = first.rotation.rotator().yaw
        max_distance = 0.0
        max_yaw = 0.0
        last = first
        for index in range(1, 9):
            sample_time = duration * index / 8.0
            last = library.extract_root_track_transform(asset, sample_time)
            location = last.translation
            dx = location.x - first_location.x
            dy = location.y - first_location.y
            dz = location.z - first_location.z
            max_distance = max(max_distance, math.sqrt(dx * dx + dy * dy + dz * dz))
            yaw = angle_delta_degrees(last.rotation.rotator().yaw, first_yaw)
            max_yaw = max(max_yaw, abs(yaw))
        end_location = last.translation
        end_dx = end_location.x - first_location.x
        end_dy = end_location.y - first_location.y
        end_dz = end_location.z - first_location.z
        return {
            "root_max_displacement_cm": max_distance,
            "root_end_displacement_cm": math.sqrt(end_dx * end_dx + end_dy * end_dy + end_dz * end_dz),
            "root_max_yaw_delta_degrees": max_yaw,
        }
    except Exception:
        return {"root_max_displacement_cm": None, "root_end_displacement_cm": None, "root_max_yaw_delta_degrees": None}


def anim_group(relative_path):
    name = relative_path.rsplit("/", 1)[-1]
    if "/" in relative_path:
        first = relative_path.split("/", 1)[0]
        if first == "AimOffsets":
            return "AimOffsets"
    match = re.match(r"([A-Za-z]+)", name)
    return match.group(1) if match else "Other"


def main():
    registry = unreal.AssetRegistryHelpers.get_asset_registry()
    project_dir = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
    docs_dir = os.path.join(project_dir, "docs")
    os.makedirs(docs_dir, exist_ok=True)

    result = {}
    lines = [
        "# M1 — جرد حركات شخصيات Paragon المرشحة",
        "",
        "مصدر البيانات: Asset Registry داخل المحرر، وليس أسماء الملفات فقط. `Root Motion` هنا هو خيار الحركة نفسه (`bEnableRootMotion`) كما تراه Unreal.",
        "",
    ]

    for character, info in PACKS.items():
        folder = info["folder"]
        assets = registry.get_assets_by_path(folder, recursive=True)
        class_counts = {}
        animations = []
        montages = []
        blendspaces = []

        for asset_data in assets:
            class_name = str(asset_data.asset_class_path.asset_name)
            class_counts[class_name] = class_counts.get(class_name, 0) + 1
            package_name = str(asset_data.package_name)
            if class_name == "AnimSequence":
                if "/Animations/" in package_name:
                    relative = package_name.split("/Animations/", 1)[1]
                else:
                    relative = package_name.rsplit("/", 1)[-1]
                row = {
                    "name": relative.rsplit("/", 1)[-1],
                    "relative_path": relative,
                    "asset_path": package_name,
                    "duration_seconds": tag_float(asset_data, "SequenceLength"),
                    "frames": tag_float(asset_data, "NumFrames"),
                    "root_motion": as_bool(asset_data.get_tag_value("bEnableRootMotion")),
                    "additive": str(asset_data.get_tag_value("AdditiveAnimType") or ""),
                    "skeleton": str(asset_data.get_tag_value("Skeleton") or ""),
                }
                row.update(root_motion_stats(asset_data.get_asset()))
                row["root_motion_data"] = bool(
                    row["root_max_displacement_cm"] is not None
                    and (row["root_max_displacement_cm"] > 1.0 or row["root_max_yaw_delta_degrees"] > 1.0)
                )
                animations.append(row)
            elif class_name == "AnimMontage":
                montages.append(package_name)
            elif "BlendSpace" in class_name:
                blendspaces.append(package_name)

        mesh = unreal.load_asset(info["mesh"])
        pelvis_parent = str(mesh.get_bone_parent("pelvis")) if mesh else ""
        root_children = mesh.get_bone_children("root") if mesh else []
        has_root = bool(mesh and pelvis_parent == "root" and len(root_children) > 0)

        animations.sort(key=lambda row: row["relative_path"].lower())
        montages.sort()
        blendspaces.sort()
        root_motion_count = sum(1 for row in animations if row["root_motion"])
        root_motion_data_count = sum(1 for row in animations if row["root_motion_data"])
        groups = {}
        for row in animations:
            group = anim_group(row["relative_path"])
            groups[group] = groups.get(group, 0) + 1

        result[character] = {
            "folder": folder,
            "primary_mesh": info["mesh"],
            "has_root_bone": has_root,
            "asset_counts": class_counts,
            "anim_sequence_count": len(animations),
            "anim_montage_count": len(montages),
            "blendspace_count": len(blendspaces),
            "root_motion_count": root_motion_count,
            "root_motion_data_count": root_motion_data_count,
            "groups": groups,
            "animations": animations,
            "montages": montages,
            "blendspaces": blendspaces,
        }

        lines.extend([
            f"## {character}",
            "",
            f"- الحزمة: `{folder}` — موجودة، وفيها {len(assets)} أصلاً مسجلاً.",
            f"- المجسم الأساسي المستخدم في الجرد: `{info['mesh']}`.",
            f"- عظمة `root`: {'موجودة' if has_root else 'غير مؤكدة'}؛ parent العظمة `pelvis` هو `{pelvis_parent}`.",
            f"- AnimSequence: **{len(animations)}**؛ AnimMontage جاهز: **{len(montages)}**؛ BlendSpace/AimOffset: **{len(blendspaces)}**.",
            f"- الحركات التي فيها `bEnableRootMotion=True`: **{root_motion_count}** من {len(animations)}؛ الحركات التي في مسار `root` إزاحة أو دوران فعلي: **{root_motion_data_count}**.",
            "",
            "### توزيع الأسماء حسب البادئة",
            "",
            "| المجموعة | العدد |",
            "|---|---:|",
        ])
        for group, count in sorted(groups.items(), key=lambda item: (-item[1], item[0])):
            lines.append(f"| `{group}` | {count} |")

        lines.extend([
            "",
            "### كل الحركات",
            "",
            "| الحركة | المدة (ث) | الإطارات | RM مفعّل | حركة Root فعلية | أقصى إزاحة Root (سم) | أقصى دوران Root (درجة) | Additive |",
            "|---|---:|---:|---|---|---:|---:|---|",
        ])
        for row in animations:
            duration = "-" if row["duration_seconds"] is None else f"{row['duration_seconds']:.3f}"
            frames = "-" if row["frames"] is None else str(int(row["frames"]))
            root_motion = "نعم" if row["root_motion"] else "لا"
            root_data = "نعم" if row["root_motion_data"] else "لا"
            max_disp = "-" if row["root_max_displacement_cm"] is None else f"{row['root_max_displacement_cm']:.1f}"
            max_yaw = "-" if row["root_max_yaw_delta_degrees"] is None else f"{row['root_max_yaw_delta_degrees']:.1f}"
            additive = "" if row["additive"] in ("", "None", "AAT_None") else row["additive"]
            lines.append(f"| `{row['relative_path']}` | {duration} | {frames} | {root_motion} | {root_data} | {max_disp} | {max_yaw} | {additive} |")

        if montages:
            lines.extend(["", "### Montages الجاهزة", ""])
            for path in montages:
                lines.append(f"- `{path}`")
        lines.append("")

    inventory_md = os.path.join(docs_dir, "animation-inventory.md")
    inventory_json = os.path.join(docs_dir, "animation-inventory.json")
    with open(inventory_md, "w", encoding="utf-8", newline="\n") as file:
        file.write("\n".join(lines))
    with open(inventory_json, "w", encoding="utf-8", newline="\n") as file:
        json.dump(result, file, ensure_ascii=False, indent=2)

    print("WROTE", inventory_md)
    print("WROTE", inventory_json)
    for character, data in result.items():
        print(character, data["anim_sequence_count"], "root", data["has_root_bone"], "rmflag", data["root_motion_count"], "rmdata", data["root_motion_data_count"])


main()
