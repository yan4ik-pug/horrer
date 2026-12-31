# what the shops and the game need in the projects made by Capacitor: python3 patch.py app_dir version number
import sys,re,os,plistlib
from PIL import Image
A,VN,VC=sys.argv[1:4];R=os.path.realpath(os.path.dirname(__file__)+'/../..');rd=lambda p:open(p,encoding='utf8').read()
def wr(p,t): os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf8').write(t)
# ---- Android: lying, whole screen, the screen doesn't go out, nothing but the internet
D=A+'/android/app/';g=rd(D+'build.gradle')
g=re.sub(r'versionCode \d+',f'versionCode {VC}',g);g=re.sub(r'versionName "[^"]*"',f'versionName "{VN}"',g)
if 'signingConfigs' not in g:
    g=g.replace('    buildTypes {\n        release {','    signingConfigs {\n        release {\n            if (project.hasProperty("KS")) { storeFile file(KS); storePassword KP; keyAlias "upload"; keyPassword KP }\n        }\n    }\n    buildTypes {\n        release {\n            signingConfig signingConfigs.release',1);assert 'signingConfig signingConfigs' in g
wr(D+'build.gradle',g)
p=D+'src/main/AndroidManifest.xml';m=rd(p)
if 'sensorLandscape' not in m: m=m.replace('<activity','<activity\n            android:screenOrientation="sensorLandscape"',1)
m=m.replace('android:allowBackup="true"','android:allowBackup="true" android:appCategory="game"') if 'appCategory' not in m else m
if 'glEsVersion' not in m: m=m.replace('</manifest>','    <uses-feature android:glEsVersion="0x00030000" android:required="true" />\n</manifest>')
wr(p,m)
J=D+'src/main/java/com/shturm/pustelya/MainActivity.java'
wr(J,'''package com.shturm.pustelya;

import android.os.Build;
import android.os.Bundle;
import android.view.WindowManager;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle b) {
        super.onCreate(b);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams p = getWindow().getAttributes();
            p.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            getWindow().setAttributes(p);
        }
        getBridge().getWebView().getSettings().setMediaPlaybackRequiresUserGesture(false);
        bars();
    }

    private void bars() {
        WindowCompat.setDecorFitsSystemWindows(getWindow(), false);
        WindowInsetsControllerCompat c = WindowCompat.getInsetsController(getWindow(), getWindow().getDecorView());
        c.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
        c.hide(WindowInsetsCompat.Type.systemBars());
    }

    @Override
    public void onWindowFocusChanged(boolean f) {
        super.onWindowFocusChanged(f);
        if (f) bars();
    }
}
''')
im=Image.open(R+'/app/icon-512.png').convert('RGB');bg=im.getpixel((4,4))
for n,z in (('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)):
    q=D+f'src/main/res/mipmap-{n}/'
    for f in ('ic_launcher','ic_launcher_round'): im.resize((z,z),Image.LANCZOS).save(q+f+'.png')
    k=int(z*2.25);c=Image.new('RGB',(k,k),bg);w=int(k*.72);c.paste(im.resize((w,w),Image.LANCZOS),((k-w)//2,)*2);c.save(q+'ic_launcher_foreground.png')
p=D+'src/main/res/values/ic_launcher_background.xml';wr(p,re.sub(r'#\w{6,8}','#%02x%02x%02x'%bg,rd(p)))
for r,_,F in os.walk(D+'src/main/res'):
    for f in F:
        if f=='splash.png': z=Image.open(r+'/'+f).size;c=Image.new('RGB',z,(7,9,12));k=min(z)//3;c.paste(im.resize((k,k),Image.LANCZOS),((z[0]-k)//2,(z[1]-k)//2));c.save(r+'/'+f)
# ---- iPhone
I=A+'/ios/App/App/';p=I+'Info.plist';d=plistlib.load(open(p,'rb'))
L=['UIInterfaceOrientationLandscapeLeft','UIInterfaceOrientationLandscapeRight']
d.update({'CFBundleDisplayName':'Штурм','CFBundleDevelopmentRegion':'uk','UIRequiresFullScreen':True,'UIStatusBarHidden':True,'UIViewControllerBasedStatusBarAppearance':False,'ITSAppUsesNonExemptEncryption':False,'LSApplicationCategoryType':'public.app-category.action-games','UISupportedInterfaceOrientations':L,'UISupportedInterfaceOrientations~ipad':L});plistlib.dump(d,open(p,'wb'))
for r,_,F in os.walk(I+'Assets.xcassets'):
    for f in F:
        if f.endswith('.png'):
            z=Image.open(r+'/'+f).size
            if 'AppIcon' in r: im.resize(z,Image.LANCZOS).save(r+'/'+f)
            else: c=Image.new('RGB',z,(7,9,12));k=min(z)//4;c.paste(im.resize((k,k),Image.LANCZOS),((z[0]-k)//2,(z[1]-k)//2));c.save(r+'/'+f)
p=A+'/ios/App/App.xcodeproj/project.pbxproj';t=rd(p);t=re.sub(r'MARKETING_VERSION = [^;]+;',f'MARKETING_VERSION = {VN};',t);t=re.sub(r'CURRENT_PROJECT_VERSION = [^;]+;',f'CURRENT_PROJECT_VERSION = {VC};',t);wr(p,t)
