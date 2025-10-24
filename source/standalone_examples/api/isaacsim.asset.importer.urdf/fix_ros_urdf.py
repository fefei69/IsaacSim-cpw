import re

# Path to your URDF file
urdf_path = "exts/isaacsim.asset.importer.urdf/data/urdf/robots/trossen_arm_description/urdf/generated/mobile_ai.urdf"

# Read the URDF
with open(urdf_path, 'r') as f:
    content = f.read()

# Find ALL package:// references (not just trossen_arm_description)
all_packages = re.findall(r'package://([^/\s"]+)', content)
unique_packages = set(all_packages)

print(f"📦 Found references to {len(unique_packages)} different package(s):")
for pkg in unique_packages:
    count = content.count(f'package://{pkg}/')
    print(f"   - package://{pkg}/ : {count} occurrences")

# Replace ALL package:// references with relative paths
# This handles any package name, not just trossen_arm_description
content = re.sub(
    r'package://[^/]+/',
    '../../',
    content
)

# Verify all are gone
remaining = content.count('package://')
print(f"\n✅ After replacement: {remaining} 'package://' references remain")

if remaining > 0:
    print("⚠️  Warning: Some package:// references could not be replaced!")
    print("Showing remaining references:")
    for line in content.split('\n'):
        if 'package://' in line:
            print(f"   {line.strip()}")
else:
    print("🎉 All package:// references successfully replaced!")

# Save the file
with open(urdf_path, 'w') as f:
    f.write(content)

print(f"\n💾 Saved to: {urdf_path}")