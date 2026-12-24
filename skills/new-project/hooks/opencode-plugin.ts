// OpenCode V2 adapter for guard_manifest.py. Set GUARD to its absolute path.
import { spawnSync } from "node:child_process";
import { homedir } from "node:os";
import { join } from "node:path";

const GUARD =
  process.env.NEW_PROJECT_GUARD_SCRIPT ??
  join(homedir(), ".agents/skills/new-project/hooks/guard_manifest.py");

export default {
  id: "new-project-guard",
  setup: async (ctx: any) => {
    await ctx.tool.hook("execute.before", async (event: any) => {
      if (!["write", "shell", "bash", "apply_patch", "patch"].includes(event.tool)) {
        return;
      }
      const session = await ctx.session.get({ sessionID: event.sessionID });
      const result = spawnSync("python3", ["-I", GUARD], {
        input: JSON.stringify({ tool_input: event.input, cwd: session.location.directory }),
        encoding: "utf8",
        timeout: 5000,
      });
      // Python also exits 2 when it cannot open the script, so check the message.
      if (result.status === 2 && result.stderr.startsWith("Blocked:")) {
        throw new Error(result.stderr.trim());
      }
    });
  },
};
