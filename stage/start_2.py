# Tiny introduction to sublayer

from pxr import Usd, Sdf
import os

file_path = "start_2.usda"
# Create a new stage
stage = Usd.Stage.CreateNew(file_path)

root = stage.GetRootLayer()
print(os.path.relpath(root.identifier))

# create a sublayer
layer_1 = Sdf.Layer.CreateNew("sub_1.usda")
rel_path = "./" + os.path.basename(layer_1.identifier)

root.subLayerPaths.append(rel_path)

# Add prim
stage.DefinePrim("/World", "Xform")
stage.Save()
layer_1.Save()

# print is used to export it as string of the stage,
# which is the content of the .usda file.
print(root.ExportToString())