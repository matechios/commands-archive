'use strict';
// Read the signed-in developer account from Firebase CLI.
const path = require('node:path');
const {execFileSync} = require('node:child_process');

function firebaseLibrary() {
  try {
    const root = execFileSync('npm', ['root','-g'], {encoding:'utf8'}).trim();
    const lib = path.join(root,'firebase-tools','lib');
    require.resolve(path.join(lib,'auth.js'));
    return name=>require(path.join(lib,name+'.js'));
  } catch {
    throw Error('Cần Node.js 22+, npm và Firebase CLI cài bằng npm install -g firebase-tools.');
  }
}

function currentAccount(load) {
  if(process.env.FIREBASE_TOKEN)throw Error('Bỏ FIREBASE_TOKEN trước khi dùng phiên Firebase CLI cá nhân.');
  const account=load('auth').getGlobalDefaultAccount();
  if(!account?.user?.email || !account.tokens?.refresh_token)
    throw Error('Chưa có phiên Firebase CLI cá nhân. Chạy firebase login bằng email của bạn.');
  return account;
}

async function authenticate(project,service,expected) {
  const load=firebaseLibrary();
  const account=currentAccount(load),email=account.user.email;
  console.log('Firebase CLI:',email,'·',service,project);
  if(expected && expected!==email)
    throw Error('Email mặc định đã thay đổi. Kiểm tra tài khoản trước khi đọc Remote Config.');
  // The second argument disables fallback to Application Default Credentials.
  const active=await load('requireAuth').requireAuth({...account,project},true);
  if(active!==email)throw Error('Không xác minh được email Firebase CLI. Kiểm tra firebase login:list.');
  return load;
}

if(require.main===module){
  try{console.log('Firebase CLI:',currentAccount(firebaseLibrary()).user.email)}
  catch(e){console.error(e.message);process.exitCode=1}
}
module.exports={authenticate};

