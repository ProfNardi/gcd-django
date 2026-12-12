# Contributing to the GCD web application

This page is the short version. The [README](README.md) and the
[development guides](docs/development/CORE_SETUP.md) hold the details.

## Talk first

The [gcd-tech list](https://groups.google.com/group/gcd-tech/) is the main
place for discussion. If you are new to the code, write there before you
start on a fix. Problems with the code and ideas go in the
[issues](https://github.com/GrandComicsDatabase/gcd-django/issues).

## Set up

Start with the
[development environment chooser](docs/development/CORE_SETUP.md). The
default setup uses Docker Compose:

```bash
git clone --branch beta \
  https://github.com/GrandComicsDatabase/gcd-django.git
cd gcd-django
./bin/dev setup
```

The same page links the native macOS, Ubuntu and WSL2 guides and the
VS Code Dev Container. For failures, see
[troubleshooting](docs/development/TROUBLESHOOTING.md).

## Branches

`beta` is the development branch. Start your branch from `beta` and open
the pull request against `beta`. `master` is, in general, the production
deployment.

## Tests

The tests use pytest. With Docker, run all of them or one folder:

```bash
./bin/dev test
./bin/dev test apps/gcd/tests
```

The native and Dev Container guides give the command for their setup. On
every pull request against `beta`, a GitHub workflow runs a set of these
tests.

## Before you change a page

Most pages and edits run through a few shared pieces. Change or extend
the shared piece instead of adding a second one for one page:

- Data changes go through the editing queue of `apps/oi`: a changeset
  holds revisions, and its approval writes them to the records
  (`Changeset`, `Revision` and `commit_to_display` in
  `apps/oi/models.py`). What differs between record types goes in the
  methods each revision type overrides, such as `_pre_save_object`.
  New add views call `add_generic` in `apps/oi/views.py`.
- A deleted record keeps its row with `deleted` set
  (`apps/gcd/models/gcddata.py`); queries of records filter on
  `deleted=False`.
- Lists are django-tables2 tables shown by `generic_sortable_list` in
  `apps/gcd/views/details.py`. The table classes sit next to their
  models, such as `CoverSeriesTable` in `apps/gcd/models/cover.py`.
- Pages extend `templates/gcd/tw_base.html` and reuse the parts in
  `templates/gcd/bits/` and the template tags of each app.
- Styles come from Tailwind: `static/css/output.css` is generated and
  committed, and this repository has no CSS build step, so use classes
  that are already in it.
- Text in templates is marked for translation with `{% trans %}`;
  search uses haystack (`apps/gcd/search_indexes.py`); forms pick
  records through `apps/select`.

Each page makes few database queries, and always the same number,
whatever the number of issues, stories or sequences it shows.

Python code follows "Standards and Best Practices" on the wiki page
[Web Site Project Page](https://docs.comics.org/wiki/Web_Site_Project_Page):
PEP 8, so lines of at most 79 characters, and PEP 257 docstrings.

The rules for the data are on the wiki, starting from
[Formatting Documentation][formatting]; issue numbers follow
[Issue Numbers](https://docs.comics.org/wiki/Issue_Numbers) and
[Display Volume with Issue Number][volume].

Before the pull request, check:

1. which shared piece already does this;
2. which other pages use the same template, table, tag or URL;
3. which wiki page covers the fields it shows or edits;
4. how many queries the page makes, and whether the number grows with
   the rows.

## Pull requests

- Fill in the [pull request template](.github/PULL_REQUEST_TEMPLATE.md):
  what the change does and why, and how you checked it.
- If no one seems to be paying attention, ask on the gcd-tech list.

## Wrong data and security

- Wrong data in a record, such as a credit, a date or a name, is not a
  problem of the code. Report it to the
  [Error Tracker](https://errors.comics.org/enter_bug.cgi?product=GCD):
  "Report Information" on an issue page and "let us know" at the foot of a
  page fill in the address of the page.
- Never report a security problem in a public issue. Follow
  [SECURITY.md](SECURITY.md).

## More

The [Technical section on docs.comics.org][technical] and the
[wiki](https://github.com/GrandComicsDatabase/gcd-django/wiki) describe
how the project works.

[technical]: https://docs.comics.org/wiki/Main_Page#Technical_Details
[formatting]: https://docs.comics.org/wiki/Formatting_Documentation
[volume]: https://docs.comics.org/wiki/Display_Volume_with_Issue_Number
