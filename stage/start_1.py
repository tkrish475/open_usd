# A simple example to create a new stage and add a prim to it,
# then export the stage as a string.The string can be saved as
# a .usda file, which is a human-readable format for USD stages.

from pxr import Usd

file_path = "start_1.usda"
# Create a new stage
stage = Usd.Stage.CreateNew(file_path)

# Add prim
stage.DefinePrim("/World", "Xform")

stage.Save()

# print is used to export it as string of the stage,
# which is the content of the .usda file.
print(stage.ExportToString(addSourceFileComment=False))