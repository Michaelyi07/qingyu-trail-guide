import http from 'node:http'
import {readFile} from 'node:fs/promises'
const allowed = new Map([['/','index.html'],['/index.html','index.html'],['/style.css','style.css'],['/app.js','app.js']])
const mime={html:'text/html',css:'text/css',js:'text/javascript',svg:'image/svg+xml'}
const server=http.createServer(async(req,res)=>{
  const file=allowed.get(req.url.split('?')[0])
  if(!file||req.method!=='GET'){res.writeHead(404);res.end();return}
  try{
    const data=await readFile(new URL(file,import.meta.url))
    res.writeHead(200,{'Content-Type':mime[file.split('.').pop()]+'; charset=utf-8','Cache-Control':'no-store','Content-Security-Policy':"default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; connect-src 'none'; object-src 'none'"})
    res.end(data)
  }catch{res.writeHead(500);res.end('Local file unavailable')}
})
server.requestTimeout=10000
server.listen(0,'127.0.0.1',()=>console.log('http://127.0.0.1:'+server.address().port+'/'))
