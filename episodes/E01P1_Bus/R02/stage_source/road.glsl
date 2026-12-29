vec2 worldAt(float depth){
 return vec2(travel(t)+eye.x,eye.z)+(pos-eye).xz*((depth-eye.y)/max(pos.y-eye.y,.025));
}
vec3 landscape(){
 vec2 far=worldAt(540.);
 float z=far.y/540.;
 vec3 sky=mix(vec3(.914,.970,.997),vec3(.62,.85,.995),smoothstep(-.035,.34,z));
 float hill=.052+.026*sin(.024*far.x)+.013*sin(.051*far.x+1.42)+.006*sin(.092*far.x);
 vec3 view=mix(vec3(.688,.83,.82),sky,smoothstep(hill-.009,hill+.009,z));
 vec2 grove=worldAt(33.);
 float v=.735-.033*grove.y+.032*sin(grove.x*.126);
 vec3 a=textureLod(trees,vec2(wrap(grove.x*.0201+.102),clamp(v,.02,.92)),1.48).rgb;
 view=mix(view,mix(a,vec3(.862,.952,.989),.40),smoothstep(.317,.425,v));
 vec2 tree=worldAt(11.7);
 float cell=floor(tree.x/8.12);
 float x=tree.x-rowX(cell);
 float y=tree.y;
 float bark=(1.-smoothstep(.091,.28,abs(x+.064*y-.04-.045*sin(1.4*y))))*smoothstep(-.8,.03,y)*(1.-smoothstep(3.2,4.7,y));
 view=mix(view,vec3(.48,.609,.573)+.05*smoothstep(-.24,.18,x),.66*bark*crown(cell));
 float d=length(vec2(.91*x,1.08*(y-5.93-.78*lineNoise(cell+277.))));
 float mask=1.-smoothstep(2.83,4.76,d+.25*sin(tree.x*4.23)+.12*cos(y*4.));
 float vv=clamp(.984-.068*y,.30,.927);
 vec3 branches=textureLod(trees,vec2(wrap(tree.x*.041+.64),vv),2.03).rgb;
 vec3 fresh=mix(branches*vec3(1.065,1.064,.96),vec3(.84,.957,.902),.29);
 view=mix(view,fresh,.95*crown(cell)*mask);
 vec2 hedge=worldAt(8.6);
 float nd=.30+.96*sin(.142*hedge.x+.7)+.19*sin(.45*hedge.x);
 float hv=.584-.17*(hedge.y-nd);
 vec3 leaf=textureLod(trees,vec2(wrap(hedge.x*.053),clamp(hv,.26,.898)),2.40).rgb;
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
