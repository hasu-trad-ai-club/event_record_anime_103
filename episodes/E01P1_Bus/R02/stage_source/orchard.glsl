vec2 worldAt(float depth){
 return vec2(travel(t)+eye.x,eye.z)+(pos-eye).xz*((depth-eye.y)/max(pos.y-eye.y,.025));
}

// Offset cross-fades along world x: no mirrored crowns or abrupt wrapping.
// All textures sample the production coach's supplied watercolor foliage.
vec3 orchard(float u,float v,float l){
 float s=fract(u);
 float a=.17+.012*sin(7.*u);
 float v0=clamp(v+.021*sin(9.*u+5.*v)+.023*sin(3.21*u),.016,.937);
 float id=floor(u);
 float offset=mix(.04,.31,lineNoise(id+73.));
 float off1=mix(.04,.31,lineNoise(id+1.+73.));
 vec2 q0=vec2(s*.614+offset,v0+.016*lineNoise(id+17.));
 vec2 q1=vec2((s-1.)*.614+off1,v0+.016*lineNoise(id+18.));
 float seam=smoothstep(1.-a,1.,s);
 return mix(textureLod(trees,q0,l).rgb,textureLod(trees,q1,l).rgb,seam);
}
vec3 landscape(){
 vec2 far=worldAt(540.);
 float z=far.y/540.;
 vec3 sky=mix(vec3(.914,.970,.997),vec3(.62,.85,.995),smoothstep(-.035,.34,z));
 float hill=.052+.026*sin(.024*far.x)+.013*sin(.051*far.x+1.42)+.006*sin(.092*far.x);
 vec3 view=mix(vec3(.688,.83,.82),sky,smoothstep(hill-.009,hill+.009,z));
 vec2 grove=worldAt(33.);
 float v=.634-.032*grove.y+.032*sin(grove.x*.126);
 vec3 a=orchard(grove.x*.0328+.102,v,1.40);
 view=mix(view,mix(a,vec3(.862,.952,.989),.27),smoothstep(.317,.425,v));
 vec2 tree=worldAt(11.7);
 float cell=floor(tree.x/8.12);
 float x=tree.x-rowX(cell);
 float y=tree.y;
 float bark=(1.-smoothstep(.091,.28,abs(x+.064*y-.04-.045*sin(1.4*y))))*smoothstep(-.8,.03,y)*(1.-smoothstep(3.2,4.7,y));
 view=mix(view,vec3(.48,.609,.573)+.05*smoothstep(-.24,.18,x),.66*bark*crown(cell));
 float d=length(vec2(.91*x,1.08*(y-5.93-.78*lineNoise(cell+277.))));
 float mask=1.-smoothstep(2.83,4.76,d+.25*sin(tree.x*4.23)+.12*cos(y*4.));
 float vv=clamp(.984-.068*y,.30,.927);
 vec3 branches=orchard(tree.x*.063+.64,vv,1.65);
 vec3 fresh=mix(branches*vec3(1.065,1.064,.96),vec3(.84,.957,.902),.19);
 view=mix(view,fresh,.99*crown(cell)*mask);
 // A line of smaller trees occupies a different depth, visible through gaps.
 vec2 sap=worldAt(16.3);
 float gutter=.1+.35*sin(.3*sap.x)+.33*cos(sap.x*.09+.7);
 vec3 leaf2=orchard(sap.x*.071+.672,clamp(.677-.084*(sap.y-gutter),.19,.937),1.75);
 float mask2=1.-smoothstep(3.38,5.26,sap.y+1.5*gutter);
 view=mix(view,max(vec3(.24,.48,.40),leaf2*vec3(1.02,1.061,1.01)),.52*mask2*(1.-.54*mask)*(1.-.46*bark));
 vec2 hedge=worldAt(8.6);
 float nd=.52+.86*sin(.142*hedge.x+.7)+.19*sin(.45*hedge.x);
 float hv=.584-.17*(hedge.y-nd);
 vec3 leaf=orchard(hedge.x*.082,clamp(hv,.26,.898),1.97);
 float bank=smoothstep(.397,.64,hv-.046*sin(hedge.x*2.98));
 view=mix(view,mix(leaf*vec3(.98,1.074,.89),vec3(.705,.838,.749),.32),bank);
 vec2 rail=worldAt(5.75);
 float bar=1.-smoothstep(.031,.097,abs(rail.y-.195));
 float support=(1.-smoothstep(.052,.16,abs(mod(rail.x,4.8)-2.4)))*(1.-smoothstep(.13,.19,rail.y));
 view=mix(view,vec3(.79,.851,.852),.46*support);
 view=mix(view,vec3(.883,.924,.926)+.056*smoothstep(.125,.22,rail.y),.75*bar);
 float pane=pos.x+.42*pos.z;
 view=mix(view,vec3(.949,.989,1.),.109+.092*(1.-smoothstep(.08,.29,abs(pane-.37)))+.099*(1.-smoothstep(.01,.049,abs(pane-.12))));
 return min(view+.019,vec3(1.));
}
