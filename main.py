from actix_web import web, AppRunner, TCPSite
from routes import setup_routes

async def main():
    app = web.Application()
    setup_routes(app)
    runner = AppRunner(app)
    await runner.setup()
    site = TCPSite(runner, '127.0.0.1', 8080)
    await site.start()
    print("Server started at http://127.0.0.1:8080")
    await site.stop()

if __name__ == '__main__':
    web.run_app(main())
