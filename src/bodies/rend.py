# quick studio look at a set of meshes: python helper, cycles on the cpu
import bpy,numpy as np,math
def scene(objs,out,cam=(0,10,34),at=(0,10.3,.4),fov=36,res=(620,980),spl=20,light=1.0):
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=spl;sc.cycles.use_denoising=False;sc.render.resolution_x,sc.render.resolution_y=res;sc.view_settings.view_transform='Standard'
    # game: y up, z front  -> blender: z up, -y front
    cv=lambda p:np.c_[p[:,0],-p[:,2],p[:,1]]
    for nm,P,T,col,N in objs:
        me=bpy.data.meshes.new(nm);me.from_pydata(cv(np.asarray(P)).tolist(),[],np.asarray(T).tolist());me.shade_smooth()
        if N is not None: me.normals_split_custom_set_from_vertices(cv(np.asarray(N)).tolist())
        ob=bpy.data.objects.new(nm,me);sc.collection.objects.link(ob);mt=bpy.data.materials.new(nm);mt.use_nodes=True;b=mt.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=.6;me.materials.append(mt)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.7,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
    for loc,e,s in (((-9,-14,26),5200,5),((14,-6,18),1800,6)):
        l=bpy.data.lights.new('l','AREA');l.energy=e*light;l.size=s;o=bpy.data.objects.new('l',l);o.location=loc;sc.collection.objects.link(o)
        from mathutils import Vector
        o.rotation_euler=(Vector((0,0,11))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('c');c.lens_unit='FOV';c.angle=math.radians(fov);o=bpy.data.objects.new('c',c);sc.collection.objects.link(o);sc.camera=o
    from mathutils import Vector
    C=Vector((cam[0],-cam[2],cam[1]));A=Vector((at[0],-at[2],at[1]));o.location=C;o.rotation_euler=(A-C).to_track_quat('-Z','Y').to_euler();sc.render.filepath=out;bpy.ops.render.render(write_still=True)
