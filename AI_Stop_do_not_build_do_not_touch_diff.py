#!/usr/bin/env python3
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# DO NOT MODIFY THIS FILE WITHOUT EXPLICIT USER APPROVAL.
# The build files -- AI_Stop_do_not_build_do_not_touch.py,
# AI_Stop_do_not_build_do_not_touch_diff.py, AI_Stop_do_not_build_do_not_touch_external.py,
# sync_index.py -- are the only route from the .md sources to the deploy folder.
# A change here rewrites pages wholesale and can delete deployed files, so it is
# made only on the user's explicit request, never as a side effect of another task.
"""Incremental build: redeploy only what changed since the last full build.

AI_Stop_do_not_build_do_not_touch.py is the sweep. It rebuilds the whole site and, before it starts, stamps
the moment in `build_state`. This script reads that moment and rebuilds only the
pages that moved past it:

    an article page  when its own .md is newer, or when article_template.html is
    a root page      when its own .md is newer, or when index_template.html is
    assets/, robots.txt, .nojekyll, .gitlab-ci.yml   per file, when newer

Everything else is left alone in the deploy folder. The two prunes and the
convention check run every time regardless: they read the whole corpus by
nature, and a deletion never has a newer date to be spotted by.

The date is the one thing this design cannot see through: a file whose content
changed while its date was set back looks untouched and is skipped. Nothing else
here rewrites source dates, so that only happens if something outside the
project does it.

If `build_state` is missing or unreadable, this falls back to a full AI_Stop_do_not_build_do_not_touch.
"""
from datetime import datetime

import AI_Stop_do_not_build_do_not_touch


def main():
    # Before the state is read and stamped: a copy written here is this build's
    # input, not the next build's change.
    AI_Stop_do_not_build_do_not_touch.sync_index()
    started = datetime.now()

    since = AI_Stop_do_not_build_do_not_touch.read_state()
    if since is None:
        print("build_state missing or unreadable — running a full build instead.")
        AI_Stop_do_not_build_do_not_touch.main()
        return

    print(f"Last build started {since.isoformat(timespec='seconds')}")

    # The url list is regenerated every run, before the sitemaps that follow it:
    # a new article must never be missing from it either.
    AI_Stop_do_not_build_do_not_touch.collect_articles()
    if not any(c["articles"] for c in AI_Stop_do_not_build_do_not_touch.COLLECTIONS):
        print("No md files found in articles_maths/ or articles_physics/. Add some and re-run.")
        return

    AI_Stop_do_not_build_do_not_touch.ensure_dirs()
    AI_Stop_do_not_build_do_not_touch.copy_static(since)

    nav = AI_Stop_do_not_build_do_not_touch.nav_pool()

    article_tpl = AI_Stop_do_not_build_do_not_touch.newer_than(AI_Stop_do_not_build_do_not_touch.SRC / "article_template.html", since)
    index_tpl = AI_Stop_do_not_build_do_not_touch.newer_than(AI_Stop_do_not_build_do_not_touch.SRC / "index_template.html", since)
    # The two build scripts are dependencies too: a page list entry, a template
    # placeholder or a CSS scope changed in them leaves no newer .md behind, so
    # without this test the deployed pages keep the old markup and stay stale
    # while the build reports success.
    code_changed = (AI_Stop_do_not_build_do_not_touch.newer_than(AI_Stop_do_not_build_do_not_touch.SRC / "AI_Stop_do_not_build_do_not_touch.py", since)
                    or AI_Stop_do_not_build_do_not_touch.newer_than(AI_Stop_do_not_build_do_not_touch.SRC / "AI_Stop_do_not_build_do_not_touch_diff.py", since))
    if article_tpl:
        print("article_template.html changed — every article page is rebuilt.")
    if index_tpl:
        print("index_template.html changed — every root page is rebuilt.")
    if code_changed:
        print("a build script changed — every root page and article page is rebuilt.")

    rebuilt = 0

    for md_name, out_name, is_menu in AI_Stop_do_not_build_do_not_touch.ROOT_PAGES:
        # A page whose deployed file is missing is built whatever its date says:
        # a rename keeps the old mtime and the target was never written.
        if (index_tpl or code_changed or AI_Stop_do_not_build_do_not_touch.newer_than(AI_Stop_do_not_build_do_not_touch.SRC / md_name, since)
                or not (AI_Stop_do_not_build_do_not_touch.DEPLOY / out_name).exists()):
            AI_Stop_do_not_build_do_not_touch.build_root_page(AI_Stop_do_not_build_do_not_touch.SRC / md_name, out_name, nav, is_menu)
            rebuilt += 1

    for coll in AI_Stop_do_not_build_do_not_touch.ordered_collections():
        if not coll["articles"]:
            if not coll.get("optional"):
                print(f"Warning: no md files in {coll['src'].name}/")
            continue
        for f in coll["articles"]:
            target = coll["deploy"] / f.relative_to(coll["src"]).with_suffix(".html")
            if article_tpl or code_changed or AI_Stop_do_not_build_do_not_touch.newer_than(f, since) or not target.exists():
                AI_Stop_do_not_build_do_not_touch.build_article(coll, f, nav)
                rebuilt += 1

    if rebuilt == 0:
        print("No source changed — nothing to redeploy.")

    AI_Stop_do_not_build_do_not_touch.prune_orphans()
    AI_Stop_do_not_build_do_not_touch.prune_legacy()
    # Sitemaps are rewritten every run: the URL set is cheap to recompute and a
    # new article must never be missing from them.
    AI_Stop_do_not_build_do_not_touch.write_sitemaps()
    # The category extracts and the site map are derived from the menus the same
    # way, and are recomputed every run too: a new category, a renamed category
    # or a menu edit must never be left out of them. write_categories() prunes
    # extracts/pages whose category is gone and writes only files that changed;
    # write_site_map() claims site_map.md/html for itself (menu body class and
    # page-local style), so the root-page loop above does not have to get it right.
    AI_Stop_do_not_build_do_not_touch.write_categories()
    AI_Stop_do_not_build_do_not_touch.write_site_map()
    AI_Stop_do_not_build_do_not_touch.run_convention_check()
    AI_Stop_do_not_build_do_not_touch.write_state(started)

    print("Done.")


if __name__ == "__main__":
    main()
