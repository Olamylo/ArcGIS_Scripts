import arcpy
import os

arcpy.env.overwriteOutput = True

# Main folder containing all scene folders
main_folder = r"\\Mylo-legion5\d\SATELLITE_IMGAGERY_V2\SOKOTO_25_12_25\UNZIP"

# Output folder for RGB images
output_folder = r"C:\Users\Admin\Documents\ArcGIS\Projects\MyProject\Sentinel2_RGB_ALL"
os.makedirs(output_folder, exist_ok=True)

# Loop through each SAFE folder
for safe_folder in os.listdir(main_folder):
    safe_path = os.path.join(main_folder, safe_folder)
    if not os.path.isdir(safe_path):
        continue

    granule_path = os.path.join(safe_path, "GRANULE")
    if not os.path.exists(granule_path):
        print(f"No GRANULE folder in {safe_folder}, skipping...")
        continue

    # Each GRANULE folder may contain a single subfolder
    for granule in os.listdir(granule_path):
        img_data = os.path.join(granule_path, granule, "IMG_DATA", "R10m")
        if not os.path.exists(img_data):
            print(f"No R10m folder in {granule}, skipping...")
            continue

        # Find B02, B03, B04
        try:
            b02 = os.path.join(img_data, [f for f in os.listdir(img_data) if "_B02_10m.jp2" in f][0])
            b03 = os.path.join(img_data, [f for f in os.listdir(img_data) if "_B03_10m.jp2" in f][0])
            b04 = os.path.join(img_data, [f for f in os.listdir(img_data) if "_B04_10m.jp2" in f][0])
        except IndexError:
            print(f"One or more bands missing in {img_data}, skipping...")
            continue

        # Output file name based on SAFE folder
        out_name = f"{safe_folder}_RGB.tif"
        out_path = os.path.join(output_folder, out_name)

        # Composite bands in RGB order: Red=B04, Green=B03, Blue=B02
        try:
            arcpy.management.CompositeBands([b04, b03, b02], out_path)
            print(f"Created {out_path}")
        except Exception as e:
            print(f"Failed to create RGB for {safe_folder}: {e}")