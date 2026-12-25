# Command line

The program takes its command line from `GetHostArgc` and `GetHostArgv`, joins the words and looks for `-name` (`has_option`, 0x2ba70).
On the console there is none. The names it asks for, by what they are about:

| About | Names |
|---|---|
| Start | `enable_skip_main_menu` `skipprologue` `enable_all_progressions_unlocked` `demo` `techdemo` `appname` `unattended` `unAttended` |
| Files | `nosdfmount` `sdfmount` `nosdfonly` `sdfonly` `nosdfmagiccheck` `nopsarc` `assertonmissingfile` `fileopenlog` `loctext_packtype` `nostreamingresident` `threadloadtiming` |
| Picture | `720p` `fullscreen` `windowed` `fakefullscreen` `enablegraphics` `fpslimit` `nofpslimit` `noplanereflection` `planereflection` `nossr` `constantbufferlights` `noconstantbufferlights` `meshstreaming` `noshaderpackagecache` `noerrorprimitives` `enablePhotoMode` |
| Sound | `nosound` `mutemusic` `noav` `forcefivepointone` `displaysounderror` |
| Input | `norumble` `inputswithoutfocus` `orbisbuttons` |
| World | `noPhysSimulate` `nocollisioneffects` `navigationdebugenable` |
| Scripts | `scriptdebug` `testPrecompiledGraphs` `testRecompileGraphs` `discardgraphs` `nodiscardgraphs` `nodebugmodules` |
| Program | `noaffinity` `loadsettings` `simulateconsole` `nohardwareInit` `debugattach` `perfstudio` `boom` `noboom` `allowIgnoreAsserts` `nodebuglog` `noleakslog` `nomsdevoutdebug` `nojuicewarnings` `xb1addps4` |

`enable_skip_main_menu` sets the byte at +8 of `GameUI::Client::MainMenuLaunchSettings`. Tried in the port: it is set, and the title still waits
for a button. Most others have not been tried.
