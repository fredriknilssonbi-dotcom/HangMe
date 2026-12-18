const fs=require('node:fs');const vm=require('node:vm');const assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/index.html','utf8');
const source=html.match(/function solve[\s\S]*?(?=function render)/)[0];
const ctx=vm.createContext({points:[],H:null,$:id=>({value:id==='w'?210:297})});vm.runInContext(source,ctx);
const transforms=[[1,0,100,0,1,100,0,0],[2,.1,300,.2,2,200,.0002,.0001],[1,.3,200,-.2,1.5,300,-.00015,.0002],[.8,-.4,500,.3,1.2,400,.0003,-.0001]];
let max=0,count=0;
for(const t of transforms){const project=([x,y])=>{let d=t[6]*x+t[7]*y+1;return [(t[0]*x+t[1]*y+t[2])/d,(t[3]*x+t[4]*y+t[5])/d]};ctx.points=[[0,0],[210,0],[210,297],[0,297]].map(project);ctx.H=ctx.calibrate();for(let x=-1000;x<=1000;x+=500)for(let y=-750;y<=750;y+=375){let p=ctx.map(project([x,y]));let e=Math.hypot(p[0]-x,p[1]-y);max=Math.max(max,e);count++;assert.ok(e<.1);}}
ctx.points=[[0,0],[1,1],[0,1],[1,0]];assert.throws(()=>ctx.calibrate());
console.log({count,max,invalidGeometry:'rejected'});