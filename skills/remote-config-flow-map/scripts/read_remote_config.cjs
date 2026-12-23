'use strict';
// Read the active production template once. Keep its version for the reviewed snapshot.
const fs=require('node:fs');
const {authenticate}=require('./dev_account.cjs');

async function main(){
  const [project,output,...extra]=process.argv.slice(2);
  if(!/^[a-z][a-z0-9-]*[a-z0-9]$/.test(project||'')||!output||extra.length)
    throw Error('Dùng node scripts/read_remote_config.cjs PROJECT_ID NEW_PRIVATE_FILE.json');
  if(fs.existsSync(output))throw Error('Tệp đích đã tồn tại. Chọn đường dẫn mới.');
  const load=await authenticate(project,'Remote Config');
  let template;
  try {
    template=await load('remoteconfig/get').getTemplate(project);
  } catch(error) {
    const reason=error.original||error;
    const status=reason.status||reason.context?.response?.statusCode||reason.code;
    if(Number(status)===403)throw Error('Tài khoản trên chưa được phép đọc Remote Config của '+project+'. Kiểm tra quyền cloudconfig.configs.get.');
    if(Number(status)===401)throw Error('Phiên Firebase CLI không còn hiệu lực. Đăng nhập lại bằng tài khoản của bạn.');
    throw Error('Không đọc được Remote Config của '+project+'. Kiểm tra kết nối, phiên Firebase CLI và quyền đọc.');
  }
  if(!template||typeof template!=='object'||Array.isArray(template))throw Error('Phản hồi Remote Config không hợp lệ.');
  fs.writeFileSync(output,JSON.stringify(template,null,2)+'\n',{mode:0o600,flag:'wx'});
  console.log('Remote Config',project,'· phiên bản',template.version?.versionNumber||'chưa xác định');
}
main().catch(e=>{console.error(e.message);process.exitCode=1});

