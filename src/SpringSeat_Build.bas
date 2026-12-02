' ME1670 QS Coilover: Upper Spring Seat
' Builds the part in the same order as the tutorial, with SolidWorks default
' feature names and no Fix relations. Checks mass after each step against the
' tutorial values and reports the feature tree and sketch status at the end.
'
' Run from SolidWorks: Tools > Macro > New (save it anywhere), paste this
' whole file into the module that opens, then press F5.

Option Explicit

Dim swApp As SldWorks.SldWorks
Dim Part As SldWorks.ModelDoc2
Dim Ext As SldWorks.ModelDocExtension
Dim SM As SldWorks.SketchManager
Dim FM As SldWorks.FeatureManager
Dim LogText As String

Const MM As Double = 0.001
Const TOL_G As Double = 0.2

Sub main()
    Set swApp = Application.SldWorks
    Set Part = swApp.NewDocument(swApp.GetUserPreferenceStringValue(swDefaultTemplatePart), 0, 0, 0)
    If Part Is Nothing Then
        MsgBox "Could not create a new part from the default template."
        Exit Sub
    End If
    Set Ext = Part.Extension
    Set SM = Part.SketchManager
    Set FM = Part.FeatureManager

    Dim oldInputDim As Boolean
    oldInputDim = swApp.GetUserPreferenceToggle(swInputDimValOnCreate)
    swApp.SetUserPreferenceToggle swInputDimValOnCreate, False

    ' Set up: MMGS units and 6061 Alloy
    Ext.SetUserPreferenceInteger swUnitSystem, swDetailingNoOptionSpecified, swUnitSystem_MMGS
    Part.SetMaterialPropertyName2 Part.ConfigurationManager.ActiveConfiguration.Name, "SOLIDWORKS Materials", "6061 Alloy"

    If Not Step1_Disk() Then GoTo Done
    If Not Step2_Chamfer() Then GoTo Done
    If Not Step3_Counterbore() Then GoTo Done
    If Not Step4_Undercut() Then GoTo Done
    If Not Step5_Recess() Then GoTo Done
    If Not Step6_FilletR10() Then GoTo Done
    If Not Step7_Notch() Then GoTo Done
    If Not Step8_FilletR6() Then GoTo Done

Done:
    SM.AddToDB = False
    swApp.SetUserPreferenceToggle swInputDimValOnCreate, oldInputDim
    Part.ClearSelection2 True
    Part.ShowNamedView2 "*Isometric", 7
    Part.ViewZoomtofit2
    AuditTree
    AddLog "Final mass: " & Format(MassG(), "0.00") & " g  (tutorial: 107.55 g)"
    MsgBox LogText, vbInformation, "Spring seat build report"
End Sub

' ---------------------------------------------------------------- steps

Function Step1_Disk() As Boolean
    ' Top Plane, circle on the origin, diameter 82. Extruded Boss/Base, Blind 19.
    If Not SketchOnPlane("Top Plane") Then AddLog "1: could not select Top Plane": Exit Function
    If Not CircleAtOrigin(82 * MM) Then AddLog "1: circle failed": Exit Function
    Dim sk As SldWorks.Feature
    Set sk = EndSketch("1 sketch")
    Part.ClearSelection2 True
    sk.Select2 False, 0
    Dim f As SldWorks.Feature
    Set f = FM.FeatureExtrusion3(True, False, False, swEndCondBlind, 0, 19 * MM, 0, _
        False, False, False, False, 0, 0, False, False, False, False, _
        True, True, True, swStartSketchPlane, 0, False)
    If f Is Nothing Then AddLog "1: extrude failed": Exit Function
    Step1_Disk = CheckMass("1 " & f.Name, 270.92)
End Function

Function Step2_Chamfer() As Boolean
    ' Chamfer, Angle Distance, 8 at 62 degrees on the top outer edge.
    ' The distance must run down the side. Tries without flip, then with flip.
    Dim opts As Variant, i As Integer, f As SldWorks.Feature, firstName As String
    opts = Array(swFeatureChamferTangentPropagation, _
                 swFeatureChamferTangentPropagation Or swFeatureChamferFlipDirection)
    For i = 0 To 1
        Part.ClearSelection2 True
        Ext.SelectByID2 "", "EDGE", 41 * MM, 19 * MM, 0, False, 1, Nothing, 0
        Set f = FM.InsertFeatureChamfer(opts(i), swChamferAngleDistance, 8 * MM, _
                    62 * 3.14159265358979 / 180, 0, 0, 0, 0)
        If Not f Is Nothing Then
            If firstName = "" Then firstName = f.Name
            If Near(MassG(), 234.18) Then
                If f.Name <> firstName Then f.Name = firstName
                Step2_Chamfer = CheckMass("2 " & f.Name & IIf(i = 1, " (flipped)", ""), 234.18)
                Exit Function
            End If
            DeleteFeature f
        End If
    Next i
    AddLog "2: chamfer did not reach 234.18 g either way"
End Function

Function Step3_Counterbore() As Boolean
    ' Hole Wizard, Counterbore, ANSI Metric, Hex Bolt, M5 with custom sizing:
    ' 31.5 through all, counterbore 43 x 4. Position point on the origin.
    Part.ClearSelection2 True
    If Not Ext.SelectByID2("", "FACE", 0, 19 * MM, 0, False, 0, Nothing, 0) Then
        AddLog "3: could not select the top face": Exit Function
    End If
    Dim f As SldWorks.Feature
    Set f = FM.HoleWizard5(swWzdCounterBore, swStandardAnsiMetric, swStandardAnsiMetricHexBolt, _
        "M5", swEndCondThroughAll, 31.5 * MM, 19 * MM, 0, _
        43 * MM, 4 * MM, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, _
        "", False, True, True, True, True, False)
    If f Is Nothing Then AddLog "3: Hole Wizard failed": Exit Function

    ' Tie the hole's position point to the origin
    Dim subF As SldWorks.Feature
    Set subF = f.GetFirstSubFeature
    Do While Not subF Is Nothing
        If subF.GetTypeName2 = "ProfileFeature" Then Exit Do
        Set subF = subF.GetNextSubFeature
    Loop
    If Not subF Is Nothing Then
        Dim sk As SldWorks.Sketch
        Set sk = subF.GetSpecificFeature2
        If sk.GetConstrainedStatus <> swConstrainedStatus_FullyConstrained Then
            Part.ClearSelection2 True
            subF.Select2 False, 0
            Part.EditSketch
            Dim pts As Variant, pt As SldWorks.SketchPoint
            pts = SM.ActiveSketch.GetSketchPoints2
            If Not IsEmpty(pts) Then
                Set pt = pts(0)
                Part.ClearSelection2 True
                pt.Select4 False, Nothing
                Ext.SelectByID2 "Point1@Origin", "EXTSKETCHPOINT", 0, 0, 0, True, 0, Nothing, 0
                Part.SketchAddConstraints "sgCOINCIDENT"
            End If
            SM.InsertSketch True
            Part.EditRebuild3
        End If
    End If
    Step3_Counterbore = CheckMass("3 " & f.Name, 186.93)
End Function

Function Step4_Undercut() As Boolean
    ' Sketch on the bottom face, Offset Entities 9.5 inward from the outer edge.
    ' Extruded Cut, Blind 8.5, Flip side to cut.
    If Not SketchOnFace(35 * MM, 0, 0) Then AddLog "4: could not select the bottom face": Exit Function
    Part.ClearSelection2 True
    Ext.SelectByID2 "", "EDGE", 41 * MM, 0, 0, False, 0, Nothing, 0
    Part.SketchOffsetEntities2 9.5 * MM, False, False
    If OffsetRadius() > 41 * MM Then
        ' Went outward: delete it and offset the other way
        DeleteSketchSegments
        Part.ClearSelection2 True
        Ext.SelectByID2 "", "EDGE", 41 * MM, 0, 0, False, 0, Nothing, 0
        Part.SketchOffsetEntities2 -9.5 * MM, False, False
    End If
    If Abs(OffsetRadius() - 31.5 * MM) > 0.00001 Then AddLog "4: offset circle is not R31.5": Exit Function
    Dim sk As SldWorks.Feature
    Set sk = EndSketch("4 sketch")
    Step4_Undercut = CutToMass(sk, 8.5 * MM, True, 137.27, "4")
End Function

Function Step5_Recess() As Boolean
    ' Sketch on the bottom face, circle on the origin, diameter 49. Extruded Cut, Blind 10.
    If Not SketchOnFace(28 * MM, 0, 0) Then AddLog "5: could not select the bottom face": Exit Function
    If Not CircleAtOrigin(49 * MM) Then AddLog "5: circle failed": Exit Function
    Dim sk As SldWorks.Feature
    Set sk = EndSketch("5 sketch")
    Step5_Recess = CutToMass(sk, 10 * MM, False, 107.4, "5")
End Function

Function Step6_FilletR10() As Boolean
    ' Fillet R10 on the edge where the recess wall meets the ceiling.
    Dim f As SldWorks.Feature
    Set f = FilletEdge(24.5 * MM, 10 * MM, 0, 10 * MM)
    If f Is Nothing Then AddLog "6: fillet R10 failed": Exit Function
    Step6_FilletR10 = CheckMass("6 " & f.Name, 115.26)
End Function

Function Step7_Notch() As Boolean
    ' Top Plane, corner rectangle, left edge Midpoint to the origin,
    ' 17 wide, 60 long. Extruded Cut, Through All - Both.
    If Not SketchOnPlane("Top Plane") Then AddLog "7: could not select Top Plane": Exit Function
    Dim segs As Variant
    SM.AddToDB = True
    segs = SM.CreateCornerRectangle(0, 8.5 * MM, 0, 60 * MM, -8.5 * MM, 0)
    SM.AddToDB = False
    If IsEmpty(segs) Then AddLog "7: rectangle failed": Exit Function

    Dim i As Integer, ln As SldWorks.SketchLine
    Dim sp As SldWorks.SketchPoint, ep As SldWorks.SketchPoint
    Dim leftL As SldWorks.SketchSegment, rightL As SldWorks.SketchSegment, topL As SldWorks.SketchSegment
    For i = 0 To UBound(segs)
        Set ln = segs(i)
        Set sp = ln.GetStartPoint2
        Set ep = ln.GetEndPoint2
        If Abs(sp.X - ep.X) < 0.000001 Then
            If Abs(sp.X) < 0.000001 Then Set leftL = segs(i) Else Set rightL = segs(i)
        ElseIf topL Is Nothing Then
            Set topL = segs(i)
        End If
    Next i
    If leftL Is Nothing Or rightL Is Nothing Or topL Is Nothing Then AddLog "7: could not sort rectangle edges": Exit Function

    Part.ClearSelection2 True
    leftL.Select4 False, Nothing
    Ext.SelectByID2 "Point1@Origin", "EXTSKETCHPOINT", 0, 0, 0, True, 0, Nothing, 0
    Part.SketchAddConstraints "sgATMIDDLE"

    Part.ClearSelection2 True
    rightL.Select4 False, Nothing
    Part.AddDimension2 75 * MM, 0, 0
    Part.ClearSelection2 True
    topL.Select4 False, Nothing
    Part.AddDimension2 30 * MM, 0, 50 * MM
    Part.ClearSelection2 True

    Dim sk As SldWorks.Feature
    Set sk = EndSketch("7 sketch")
    sk.Select2 False, 0
    Dim f As SldWorks.Feature
    Set f = FM.FeatureCut4(True, False, False, swEndCondThroughAllBoth, 0, 0.01, 0.01, _
        False, False, False, False, 0, 0, False, False, False, False, _
        False, True, True, True, True, False, swStartSketchPlane, 0, False, False)
    If f Is Nothing Then AddLog "7: notch cut failed": Exit Function
    AddLog "7 " & f.Name & ": " & Format(MassG(), "0.00") & " g"
    Step7_Notch = True
End Function

Function Step8_FilletR6() As Boolean
    ' Fillet R6 on the edge where the flange underside meets the boss.
    ' Picked on the side opposite the notch.
    Dim f As SldWorks.Feature
    Set f = FilletEdge(-31.5 * MM, 8.5 * MM, 0, 6 * MM)
    If f Is Nothing Then AddLog "8: fillet R6 failed": Exit Function
    Step8_FilletR6 = CheckMass("8 " & f.Name, 107.55)
End Function

' ---------------------------------------------------------------- helpers

Sub AddLog(s As String)
    LogText = LogText & s & vbCrLf
    Debug.Print s
End Sub

Function MassG() As Double
    Part.ForceRebuild3 False
    Dim mp As Object
    Set mp = Ext.CreateMassProperty
    If mp Is Nothing Then MassG = -1 Else MassG = mp.Mass * 1000#
End Function

Function Near(g As Double, target As Double) As Boolean
    Near = Abs(g - target) <= TOL_G
End Function

Function CheckMass(label As String, target As Double) As Boolean
    Dim g As Double
    g = MassG()
    CheckMass = Near(g, target)
    AddLog label & ": " & Format(g, "0.00") & " g (expected " & Format(target, "0.00") & ")" & IIf(CheckMass, "", "  <-- MISMATCH, stopped")
End Function

Function SketchOnPlane(planeName As String) As Boolean
    Part.ClearSelection2 True
    SketchOnPlane = Ext.SelectByID2(planeName, "PLANE", 0, 0, 0, False, 0, Nothing, 0)
    If SketchOnPlane Then SM.InsertSketch True
End Function

Function SketchOnFace(x As Double, y As Double, z As Double) As Boolean
    Part.ClearSelection2 True
    SketchOnFace = Ext.SelectByID2("", "FACE", x, y, z, False, 0, Nothing, 0)
    If SketchOnFace Then SM.InsertSketch True
End Function

Function CircleAtOrigin(dia As Double) As Boolean
    ' Circle with its center Coincident to the origin and a diameter dimension.
    Dim seg As SldWorks.SketchSegment
    SM.AddToDB = True
    Set seg = SM.CreateCircleByRadius(0, 0, 0, dia / 2)
    SM.AddToDB = False
    If seg Is Nothing Then Exit Function
    Dim arc As SldWorks.SketchArc, cp As SldWorks.SketchPoint
    Set arc = seg
    Set cp = arc.GetCenterPoint2
    Part.ClearSelection2 True
    cp.Select4 False, Nothing
    Ext.SelectByID2 "Point1@Origin", "EXTSKETCHPOINT", 0, 0, 0, True, 0, Nothing, 0
    Part.SketchAddConstraints "sgCOINCIDENT"
    Part.ClearSelection2 True
    seg.Select4 False, Nothing
    Part.AddDimension2 dia * 0.8, 0, -dia * 0.8
    Part.ClearSelection2 True
    CircleAtOrigin = True
End Function

Function EndSketch(label As String) As SldWorks.Feature
    Dim sk As SldWorks.Sketch, f As SldWorks.Feature
    Set sk = SM.ActiveSketch
    Set f = sk
    SM.InsertSketch True
    If sk.GetConstrainedStatus = swConstrainedStatus_FullyConstrained Then
        AddLog label & " " & f.Name & ": fully defined"
    Else
        AddLog label & " " & f.Name & ": NOT fully defined"
    End If
    Set EndSketch = f
End Function

Function OffsetRadius() As Double
    ' Radius of the first arc in the active sketch (the offset circle)
    Dim segs As Variant, i As Integer, s As SldWorks.SketchSegment, a As SldWorks.SketchArc
    segs = SM.ActiveSketch.GetSketchSegments
    If IsEmpty(segs) Then Exit Function
    For i = 0 To UBound(segs)
        Set s = segs(i)
        If s.GetType = swSketchARC Then
            Set a = s
            OffsetRadius = a.GetRadius
            Exit Function
        End If
    Next i
End Function

Sub DeleteSketchSegments()
    Dim segs As Variant, i As Integer, s As SldWorks.SketchSegment
    segs = SM.ActiveSketch.GetSketchSegments
    If IsEmpty(segs) Then Exit Sub
    Part.ClearSelection2 True
    For i = 0 To UBound(segs)
        Set s = segs(i)
        s.Select4 True, Nothing
    Next i
    Part.EditDelete
End Sub

Sub DeleteFeature(f As SldWorks.Feature)
    ' Deletes the feature but keeps its sketch, so the sketch can be reused
    Part.ClearSelection2 True
    f.Select2 False, 0
    Ext.DeleteSelection2 0
    Part.ClearSelection2 True
End Sub

Function CutToMass(sk As SldWorks.Feature, depth As Double, flipFirst As Boolean, _
                   target As Double, label As String) As Boolean
    ' Extruded Cut, Blind. Tries the tutorial settings first, then the
    ' other direction and side, keeping the one that matches the mass.
    Dim i As Integer, flip As Boolean, rev As Boolean
    Dim f As SldWorks.Feature, firstName As String
    For i = 0 To 3
        If i < 2 Then flip = flipFirst Else flip = Not flipFirst
        rev = (i Mod 2 = 1)
        Part.ClearSelection2 True
        sk.Select2 False, 0
        Set f = FM.FeatureCut4(True, flip, rev, swEndCondBlind, 0, depth, 0, _
            False, False, False, False, 0, 0, False, False, False, False, _
            False, True, True, True, True, False, swStartSketchPlane, 0, False, False)
        If Not f Is Nothing Then
            If firstName = "" Then firstName = f.Name
            If Near(MassG(), target) Then
                If f.Name <> firstName Then f.Name = firstName
                CutToMass = CheckMass(label & " " & f.Name, target)
                Exit Function
            End If
            DeleteFeature f
        End If
    Next i
    AddLog label & ": cut did not reach " & Format(target, "0.00") & " g with any direction"
End Function

Function FilletEdge(x As Double, y As Double, z As Double, r As Double) As SldWorks.Feature
    Part.ClearSelection2 True
    If Not Ext.SelectByID2("", "EDGE", x, y, z, False, 1, Nothing, 0) Then Exit Function
    Dim e As Variant
    Set FilletEdge = FM.FeatureFillet3(195, r, 0, 0, 0, 0, 0, e, e, e, e, e, e, e)
End Function

Sub AuditTree()
    ' Lists the feature tree and checks every sketch for full definition and Fix relations
    Dim f As SldWorks.Feature, sf As SldWorks.Feature, started As Boolean
    AddLog ""
    AddLog "--- Feature tree ---"
    Set f = Part.FirstFeature
    Do While Not f Is Nothing
        If started Then
            If f.GetTypeName2 = "ProfileFeature" Then
                AddLog SketchReport(f)
            Else
                AddLog f.Name
                Set sf = f.GetFirstSubFeature
                Do While Not sf Is Nothing
                    If sf.GetTypeName2 = "ProfileFeature" Then AddLog "    " & SketchReport(sf)
                    Set sf = sf.GetNextSubFeature
                Loop
            End If
        End If
        If f.GetTypeName2 = "OriginProfileFeature" Then started = True
        Set f = f.GetNextFeature
    Loop
End Sub

Function SketchReport(f As SldWorks.Feature) As String
    Dim sk As SldWorks.Sketch, rels As Variant, i As Integer, nFix As Integer
    Dim rel As SldWorks.SketchRelation, s As String
    Set sk = f.GetSpecificFeature2
    rels = sk.RelationManager.GetRelations(0)
    If Not IsEmpty(rels) Then
        For i = 0 To UBound(rels)
            Set rel = rels(i)
            If rel.GetRelationType = swConstraintType_FIXED Then nFix = nFix + 1
        Next i
    End If
    s = f.Name & ": "
    If sk.GetConstrainedStatus = swConstrainedStatus_FullyConstrained Then s = s & "fully defined" Else s = s & "NOT fully defined"
    If nFix > 0 Then s = s & ", " & nFix & " FIX relation(s)" Else s = s & ", no Fix"
    SketchReport = s
End Function
