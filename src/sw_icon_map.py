"""Tool name -> SolidWorks icon file (library built from SWX2016-Symbolwoerterbuch.xlsx, Nov 29 2026).

SAFE: names specific enough to match anywhere in step text (case sensitive, whole words, optional plural s).
BOLD: short or common words, matched only as the start of a <strong> (or right after a menu arrow, "Evaluate > Measure").
"""
SAFE = {
    # features
    'Extruded Boss/Base': 'swi_features__extruded_boss_base.png',
    'Extruded Boss': 'swi_features__extruded_boss_base.png',
    'Revolved Boss/Base': 'swi_features__revolved_boss_base.png',
    'Extruded Cut': 'swi_features__extruded_cut.png',
    'Revolved Cut': 'swi_features__revolved_cut.png',
    'Swept Cut': 'swi_features__swept_cut.png',
    'Lofted Cut': 'swi_features__lofted_cut.png',
    'Boundary Boss/Base': 'swi_features__boundary_boss_base.png',
    'Hole Wizard': 'swi_features__hole_wizard.png',
    'Simple Hole': 'swi_features__simple_hole.png',
    'Linear Pattern': 'swi_features__linear_pattern.png',
    'Circular Pattern': 'swi_features__circular_pattern.png',
    'Mirror Feature': 'swi_features__mirror_feature.png',
    'Curve Driven Pattern': 'swi_features__curve_driven_pattern.png',
    'Sketch Driven Pattern': 'swi_features__sketch_driven_patterns.png',
    'Move Face': 'swi_features__move_face.png',
    'Move/Copy Bodies': 'swi_features__move_copy_bodies.png',
    'Delete Solid/Surface': 'swi_features__delete_solid_surface.png',
    'Live Section Plane': 'swi_features__live_section_plane.png',
    'Instant3D': 'swi_features__instant3d.png',
    'Cosmetic Thread': 'swi_annotation__cosmetic_thread.png',
    # drawings
    'Hole Callout': 'swi_annotation__hole_callout.png',
    'Model View': 'swi_drawing__model_view.png',
    'Projected View': 'swi_drawing__projected_view.png',
    'Detail View': 'swi_drawing__detail_view.png',
    'Auxiliary View': 'swi_drawing__auxiliary_view.png',
    'Broken-out Section': 'swi_drawing__broken_out_section.png',
    'Standard 3 View': 'swi_drawing__standard_3_view.png',
    'Center Mark': 'swi_annotation__center_mark.png',
    'Model Items': 'swi_annotation__model_items.png',
    'Balloon': 'swi_annotation__balloon.png',
    'Auto Balloon': 'swi_annotation__auto_balloon.png',
    'Bill of Materials': 'swi_table__bill_of_materials.png',
    # sketch
    'Convert Entities': 'swi_sketch__convert_entities.png',
    'Offset Entities': 'swi_sketch__offset_entities.png',
    'Trim Entities': 'swi_sketch__trim_entities.png',
    'Extend Entities': 'swi_sketch__extend_entities.png',
    'Mirror Entities': 'swi_sketch__mirror_entities.png',
    'Dynamic Mirror Entities': 'swi_sketch__dynamic_mirror_entities.png',
    'Move Entities': 'swi_sketch__move_entities.png',
    'Copy Entities': 'swi_sketch__copy_entities.png',
    'Rotate Entities': 'swi_sketch__rotate_entities.png',
    'Scale Entities': 'swi_sketch__scale_entities.png',
    'Split Entities': 'swi_sketch__split_entities.png',
    'Linear Sketch Pattern': 'swi_sketch__linear_sketch_pattern.png',
    'Circular Sketch Pattern': 'swi_sketch__circular_sketch_pattern.png',
    'Corner Rectangle': 'swi_sketch__corner_rectangle.png',
    'Center Rectangle': 'swi_sketch__center_rectangle.png',
    '3 Point Corner Rectangle': 'swi_sketch__3_point_corner_rectangle.png',
    '3 Point Center Rectangle': 'swi_sketch__3_point_center_rectangle.png',
    'Straight Slot': 'swi_sketch__straight_slot.png',
    'Centerpoint Straight Slot': 'swi_sketch__centerpoint_straight_slot.png',
    'Centerpoint Arc': 'swi_sketch__centerpoint_arc.png',
    'Tangent Arc': 'swi_sketch__tangent_arc.png',
    '3 Point Arc': 'swi_sketch__3_point_arc.png',
    'Perimeter Circle': 'swi_sketch__perimeter_circle.png',
    'Sketch Fillet': 'swi_sketch__sketch_fillet.png',
    'Sketch Chamfer': 'swi_sketch__sketch_chamfer.png',
    'Midpoint Line': 'swi_sketch__midpoint_line.png',
    'Construction Geometry': 'swi_sketch__construction_geometry.png',
    'Exit Sketch': 'swi_sketch__sketch_or_exit_sketch.png',
    '3D Sketch': 'swi_sketch__3d_sketch.png',
    # dimensions and relations
    'Smart Dimension': 'swi_relations_and_menus__smart_dimension.png',
    'Add Relations': 'swi_relations_and_menus__add_relations.png',
    'Add Relation': 'swi_relations_and_menus__add_relations.png',
    'Display/Delete Relations': 'swi_relations_and_menus__display_delete_relations.png',
    'Fully Define Sketch': 'swi_relations_and_menus__fully_define_sketch.png',
    # reference geometry
    'Coordinate System': 'swi_reference_geometry__coordinate_system.png',
    # tools
    'Mass Properties': 'swi_tools__mass_properties.png',
    'Section Properties': 'swi_tools__section_properties.png',
    'Edit Material': 'swi_standard__edit_material.png',
    # view
    'Normal To': 'swi_standard_views__normal_to.png',
    'Zoom to Fit': 'swi_view__zoom_to_fit.png',
    'Zoom to Area': 'swi_view__zoom_to_area.png',
    'Zoom to Selection': 'swi_view__zoom_to_selection.png',
    'Rotate View': 'swi_view__rotate_view.png',
    'Previous View': 'swi_view__previous_view.png',
    'Section View': 'swi_view__section_view.png',
    'Shaded With Edges': 'swi_view__shaded_with_edges.png',
    'Hidden Lines Removed': 'swi_view__hidden_lines_removed.png',
    'Hidden Lines Visible': 'swi_view__hidden_lines_visible.png',
    'Edit Appearance': 'swi_view__edit_appearance.png',
    'View Orientation': 'swi_view__view_orientation_flyout.png',
    # assembly
    'Insert Components': 'swi_assembly__insert_components.png',
    'Insert Component': 'swi_assembly__insert_components.png',
    'Move Component': 'swi_assembly__move_component.png',
    'Rotate Component': 'swi_assembly__rotate_component.png',
    'Edit Component': 'swi_assembly__edit_component.png',
    'Mirror Components': 'swi_assembly__mirror_components.png',
    'Linear Component Pattern': 'swi_assembly__linear_component_pattern.png',
    'Circular Component Pattern': 'swi_assembly__circular_component_pattern.png',
    'Replace Components': 'swi_assembly__replace_components.png',
    'Interference Detection': 'swi_assembly__interference_detection.png',
    'Exploded View': 'swi_assembly__exploded_view.png',
    'Smart Fasteners': 'swi_assembly__smart_fasteners.png',
    'New Motion Study': 'swi_assembly__new_motion_study.png',
}
BOLD = {
    'Extrude': 'swi_features__extruded_boss_base.png',
    'Revolve': 'swi_features__revolved_boss_base.png',
    'Fillet': 'swi_features__fillet.png',
    'Chamfer': 'swi_features__chamfer.png',
    'Shell': 'swi_features__shell.png',
    'Draft': 'swi_features__draft.png',
    'Sweep': 'swi_features__sweep.png',
    'Loft': 'swi_features__loft.png',
    'Rib': 'swi_features__rib.png',
    'Dome': 'swi_features__dome.png',
    'Wrap': 'swi_features__wrap.png',
    'Thread': 'swi_features__thread.png',
    'Mirror': 'swi_features__mirror_feature.png',
    'Combine': 'swi_features__combine.png',
    'Line': 'swi_sketch__line.png',
    'Centerline': 'swi_sketch__centerline.png',
    'Circle': 'swi_sketch__circle.png',
    'Polygon': 'swi_sketch__polygon.png',
    'Ellipse': 'swi_sketch__ellipse.png',
    'Spline': 'swi_sketch__spline.png',
    'Sketch': 'swi_sketch__sketch_or_exit_sketch.png',
    'Text': 'swi_sketch__text.png',
    'Plane': 'swi_reference_geometry__plane.png',
    'Axis': 'swi_reference_geometry__axis.png',
    'Mate': 'swi_assembly__mate.png',
    'Measure': 'swi_tools__measure.png',
    'Equations': 'swi_tools__equations.png',
    'Rebuild': 'swi_standard__rebuild.png',
    'Options': 'swi_standard__options.png',
    'Undo': 'swi_standard__undo.png',
    'Save': 'swi_standard__save.png',
    'Save As': 'swi_standard__save_as.png',
    'New': 'swi_standard__new.png',
    'Isometric': 'swi_standard_views__isometric.png',
}
# words after a BOLD match that mean it is not the tool ("the Draft button" in the extrude PropertyManager)
NOT_TOOL_AFTER = ('button', 'outward', 'angle', 'tab', 'Plane', 'Face', 'face', 'edge', 'list', 'of', 'Alignment', 'View', 'Views')
# alt text of the older 36 px icon crops (icon_*.png) -> library name
ALT_ALIASES = {'Mirror': 'Mirror', 'Rectangle': 'Corner Rectangle', 'Sketch': 'Sketch', 'Mass Properties': 'Mass Properties'}

# page-specific names: on drawing pages Section View is the drawing tool, not the view toolbar section
PAGE_OVERRIDES = {'engineering-drawing-best-practices.html': {'Section View': 'swi_drawing__section_view.png'}}

def lookup(name):
    return SAFE.get(name) or BOLD.get(name) or SAFE.get(ALT_ALIASES.get(name, '')) or BOLD.get(ALT_ALIASES.get(name, ''))

# Sketch relations (Nov 30, 2026): cut from Marty's relations chart by rel_icons.py.
# Placed by patch_icons.add_relations on every course page, only where the word means the SolidWorks relation.
RELATIONS = {
    'horizontal': 'swi_relations__horizontal.png', 'vertical': 'swi_relations__vertical.png',
    'coincident': 'swi_relations__coincident.png', 'midpoint': 'swi_relations__midpoint.png',
    'perpendicular': 'swi_relations__perpendicular.png', 'perpendicularity': 'swi_relations__perpendicular.png',
    'parallel': 'swi_relations__parallel.png', 'parallelism': 'swi_relations__parallel.png',
    'tangent': 'swi_relations__tangent.png', 'tangency': 'swi_relations__tangent.png',
    'equal': 'swi_relations__equal.png', 'collinear': 'swi_relations__collinear.png',
    'concentric': 'swi_relations__concentric.png', 'coradial': 'swi_relations__coradial.png',
    'fixed': 'swi_relations__fixed.png', 'intersection': 'swi_relations__intersection.png',
    'symmetric': 'swi_relations__symmetric.png', 'symmetry': 'swi_relations__symmetric.png',
}
# pages about hand drawing: a capitalized word there is never the SolidWorks relation
HAND_DRAWING_PAGE = r'^(hd-|2-point|.*perspective|.*isometric|.*orthographic)'

# Mate types (Nov 30, 2026): cut from native SolidWorks Mate PropertyManager screenshots by mate_icons.py.
# Placed by patch_icons.add_mates where the word means the mate: a sentence about mates, an assembly page, or bold.
MATES = {
    'coincident': 'swi_mates__coincident.png', 'parallel': 'swi_mates__parallel.png',
    'perpendicular': 'swi_mates__perpendicular.png', 'tangent': 'swi_mates__tangent.png',
    'concentric': 'swi_mates__concentric.png', 'lock': 'swi_mates__lock.png',
    'distance': 'swi_mates__distance.png', 'angle': 'swi_mates__angle.png',
    'cam': 'swi_mates__cam.png', 'slot': 'swi_mates__slot.png', 'hinge': 'swi_mates__hinge.png',
    'gear': 'swi_mates__gear.png', 'rack and pinion': 'swi_mates__rack_pinion.png', 'rack pinion': 'swi_mates__rack_pinion.png',
    'screw': 'swi_mates__screw.png', 'universal joint': 'swi_mates__universal_joint.png',
    'profile center': 'swi_mates__profile_center.png', 'symmetric': 'swi_mates__symmetric.png',
    'width': 'swi_mates__width.png', 'path mate': 'swi_mates__path_mate.png', 'path': 'swi_mates__path_mate.png',
    'linear/linear coupler': 'swi_mates__linear_coupler.png', 'linear coupler': 'swi_mates__linear_coupler.png',
    'limit distance': 'swi_mates__limit_distance.png', 'limit': 'swi_mates__limit_distance.png', 'limit angle': 'swi_mates__limit_angle.png',
    'aligned': 'swi_mates__aligned.png', 'anti-aligned': 'swi_mates__anti_aligned.png',
}
# mate names that are also everyday words: icon only when capitalized
MATE_CAPITAL_ONLY = {'lock', 'distance', 'angle', 'cam', 'slot', 'hinge', 'gear', 'screw', 'width', 'path', 'symmetric', 'aligned', 'anti-aligned', 'limit'}
ASSEMBLY_PAGE = r'.*(assembl|mates)'  # Dec 1: the Introduction to Mates page counts as an assembly page
