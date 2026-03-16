# Import the `Usd` module from the `pxr` package:
from pxr import Usd, UsdGeom

# Create a new USD stage with root layer named "prims.usda":
stage: Usd.Stage = Usd.Stage.CreateNew("prims_1.usda")

# Define a new primitive at the path "/hello" on the current stage:
# usauall, (path, primtype) 
stage.DefinePrim("/hello" )

# Define a new primitive at the path "/sphere" on the current stage with the prim type, Sphere.
stage.DefinePrim("/sphere_1", "Sphere")

# Using API to define a sphere
sphere: UsdGeom.Sphere = UsdGeom.Sphere.Define(stage, "/sphere_2")
sphere.CreateRadiusAttr(2.0)

# Let create a hierarchy as well
geom_scope: UsdGeom.Scope = UsdGeom.Scope.Define(stage, "/Geometry")

# ============Both ar the same===========================================
# Define an Xform prim in the stage as a child of /Geometry called GroupTransform
# xform: UsdGeom.Xform = UsdGeom.Xform.Define(stage, "/Geometry/GroupTransform")
xform: UsdGeom.Xform = UsdGeom.Xform.Define(stage, geom_scope.GetPath().AppendPath("GroupTransform"))
# ======================================================================
# Define a Cube in the stage as a child of /Geometry/GroupTransform, called Box
cube: UsdGeom.Cube = UsdGeom.Cube.Define(stage, xform.GetPath().AppendPath("Box"))
# =======================================================================

stage.Save()