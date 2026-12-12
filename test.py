import nonebot
from nonebot import on_message
from nonebot.adapters.onebot.v11 import Adapter, Bot, MessageEvent
from clovers import Plugin
from clovers.config import Config as CloversConfig
from clovers_client import Event

CloversConfig.environ()["clovers"] = {"using_adapters": ["~onebot.v11"]}
nonebot.init(
    driver="~httpx+~websockets",
    onebot_ws_urls=["ws://192.168.31.166:3001"],
)
driver = nonebot.get_driver()
driver.register_adapter(Adapter)
nonebot.load_builtin_plugins("echo")
nonebot.load_plugin("nonebot_plugin_clovers")
from nonebot_plugin_clovers import core

plugin = Plugin[Event]()
plugin.protocol = Event
core.plugins.append(plugin)
matcher = on_message(block=False)


@matcher.handle()
async def _(bot: Bot, event: MessageEvent):
    text = event.get_plaintext()
    print("===[NoneBot]===")
    print(text, type(text))
    print("===[NoneBot]===")


@plugin.handle(None)
async def _(event: Event):
    text = event.message
    print("===[Clovers]===")
    print(text, type(text))
    print("===[Clovers]===")


if __name__ == "__main__":
    nonebot.run()
