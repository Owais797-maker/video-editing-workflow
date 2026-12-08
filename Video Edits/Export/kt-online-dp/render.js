const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [f,w,h,s] of (process.argv[2]=='av'?[['dp-av',640,640,3]]:process.argv[2]=='rate'?[['dp-rate',640,640,3]]:process.argv[2]?[['dp-kt',640,640,3],['cover-kt',1920,1080,2]]:[['dp',640,640,3],['cover',1920,1080,2]])){const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:s});
await p.goto('file://'+__dirname+'/'+f+'.html');await p.waitForTimeout(800);await p.screenshot({path:__dirname+'/kt-online-'+f+'.png'});}
await b.close();})();
