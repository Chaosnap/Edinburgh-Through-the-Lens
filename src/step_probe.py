for m in bpy.data.materials:
 if m.name not in ('Sandstone  /  Step','Sandstone  /  Wornedge'):continue
 n=m.node_tree.nodes;link=m.node_tree.links.new
 main=next(s for s in n if s.type=='BSDF_PRINCIPLED')
 col=main.inputs['Base Color'].links[0].from_socket
 em=n.new('ShaderNodeEmission')
 em.inputs['Strength'].default_value=2.
 link(col,em.inputs['Color'])
 link(em.outputs[0],next(s for s in n if s.type=='OUTPUT_MATERIAL').inputs[0])
 if args.tag.endswith('attr'):
  for t in n:
   if t.label=='Quarry':link(t.outputs['Fac'],em.inputs['Color']);em.inputs['Strength'].default_value=.25
 if args.tag.endswith('normal'):
  z=n.new('ShaderNodeVectorMath');z.operation='MULTIPLY_ADD'
  link(main.inputs['Normal'].links[0].from_socket,z.inputs[0])
  z.inputs[1].default_value=(.5,.5,.5);z.inputs[2].default_value=(.5,.5,.5)
  link(z.outputs[0],em.inputs['Color']);em.inputs['Strength'].default_value=.6
 if args.tag.endswith('flat'):
  link(main.outputs[0],next(s for s in n if s.type=='OUTPUT_MATERIAL').inputs[0])
  for x in ['Normal','Coat Normal','Coat Weight']:
   for c in list(main.inputs[x].links):m.node_tree.links.remove(c)
 if args.tag.endswith('base'):
  link(main.outputs[0],next(s for s in n if s.type=='OUTPUT_MATERIAL').inputs[0])
  for x in ['Coat Normal','Coat Weight']:
   for c in list(main.inputs[x].links):m.node_tree.links.remove(c)
