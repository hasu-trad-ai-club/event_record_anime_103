// World x is the direction of travel. Vehicle origin leaves its mark at frame 762.
const vec3 toSun=vec3(-.32,.84,.49);
float travel(float sec){float u=sec-31.75;return 8.72*u+3.1*sin(u*.167);}
float lineNoise(float x){return fract(sin(x*53.27+6.57)*893.32);}
float rowX(float cell){return 8.12*cell+4.06+2.6*(lineNoise(cell)-.5);}
float crown(float cell){return (.78+.22*lineNoise(cell+277.))*smoothstep(.08,.34,lineNoise(cell+73.));}
float glass(vec2 uv,vec4 b){
 vec2 d=min(uv-b.xy,b.zw-uv);
 return smoothstep(-.082,.082,min(d.x,d.y));
}
float beam(vec3 P, float sec){
 vec2 q=P.xz+(.64-P.y)*(toSun.xz/toSun.y);
 float trans=max(glass(q,vec4(-.668,1.142,-.310,1.78)),glass(q,vec4(-.144,1.0324,.771,1.88)));
 float xt=travel(sec)+P.x+(11.7-P.y)*toSun.x/toSun.y;
 float ht=P.z+(11.7-P.y)*toSun.z/toSun.y;
 float k=floor(xt/8.12);
 float cov=0.;
 for(int i=-1;i<=1;i++){
    float l=k+float(i);
    cov=max(cov,crown(l)*(1.-smoothstep(1.25,4.35,length(vec2(xt-rowX(l),ht-6.5-.86*lineNoise(l+277.))))));
 }
 return trans*(.99-.49*cov);
}
