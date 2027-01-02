import {createRequire} from 'module';import {pathToFileURL} from 'url';
const [root,port,cache]=process.argv.slice(2);const v=await import(pathToFileURL(createRequire(root+'/package.json').resolve('vite')).href.replace('index.cjs','dist/node/index.js'));
process.chdir(root);const s=await v.createServer({root,cacheDir:cache,server:{port:+port,strictPort:true,host:'127.0.0.1',hmr:false,watch:null}});await s.listen();console.log('ready');
