"""multiinstall: install several bags with one command. A PowerSound bag script (an addon).

    bag install media synth-addon baggytube

runs `bag install media`, then `bag install synth-addon`, then `bag install baggytube`, in that
order. If one fails the rest still install, and a summary says what didn't. Flags (words
starting with -) are passed to every install. A single-bag install is left alone.
Works with savppl too: plain names still get looked up through your trusted people.
"""
import re

TOKEN = re.compile(r'"[^"]*"|\S+')

_old_run_command = ps.run_command


def run_command(line, options):
    words = TOKEN.findall(line.strip())
    if len(words) >= 3 and words[0].lower().lstrip("/") == "bag" and words[1].lower() == "install":
        flags = [w for w in words[2:] if w.startswith("-")]
        items = []
        for w in words[2:]:
            if not w.startswith("-") and w.lower() not in (i.lower() for i in items):
                items.append(w)
        if len(items) > 1:
            failed = []
            for item in items:
                print(f"   multiinstall: {item}")
                try:
                    # ps.run_command (not _old_run_command) so other addons, like savppl, still apply
                    ps.run_command(" ".join(["bag install"] + flags + [item]), options)
                except Exception as e:
                    failed.append(item)
                    print(f"   multiinstall: {item} failed ({e})")
            done = len(items) - len(failed)
            print(f"   multiinstall: installed {done} of {len(items)}"
                  + (f"; failed: {', '.join(failed)}" if failed else ""))
            return True
    return _old_run_command(line, options)


ps.run_command = run_command
