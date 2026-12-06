import nonebot
from nonebot import on_message
from nonebot.adapters.onebot.v11 import Adapter, Bot, MessageEvent

nonebot.init(
    driver="~httpx+~websockets",
    onebot_ws_urls=["ws://192.168.31.129:3001"],
)
driver = nonebot.get_driver()
driver.register_adapter(Adapter)
nonebot.load_builtin_plugins("echo")

matcher = on_message()


@matcher.handle()
async def _(bot: Bot, event: MessageEvent):
    print("=" * 20)
    print(event.get_plaintext())
    print("=" * 20)


if __name__ == "__main__":
    nonebot.run()
