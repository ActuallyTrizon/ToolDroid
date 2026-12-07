import sys
import traceback

from cores.engine import ToolDroidEngine

if __name__ == "__main__":
    try:
        app = ToolDroidEngine()
        app.load_cogs()
        app.run()
    except KeyboardInterrupt:
        sys.exit(0)
    except Exception as e:
        print(f"Fatal Error: {e}", file=sys.stderr)
        traceback.print_exc()
        sys.exit(1)
