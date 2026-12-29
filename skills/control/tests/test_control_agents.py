"""Pane lookup and pane checks of scripts/control-agents; no live tmux."""

from datetime import datetime, timezone
from pathlib import Path
import runpy
import tempfile
from types import SimpleNamespace
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "control-agents"
agents = SimpleNamespace(**runpy.run_path(str(SCRIPT)))

HOME = Path("/home/chakrit")
DOCUMENTS = HOME / "Documents"
MACHINE = agents.MachineControl("lz49", DOCUMENTS)
ACME = agents.OrgControl("lz49", DOCUMENTS / "acme")
# `tmux list-panes -a -F '#{pane_id}\t#{pane_current_path}\t#{@agent}'`; an untagged
# pane prints an empty name.
PANES = agents.parse_tagged(f"%1\t{HOME}\t\n"
                            f"%7\t{DOCUMENTS}/acme/web\tlz49:acme:web\n"
                            f"%9\t{DOCUMENTS}/acme/API_v2\tlz49:acme:api_v2\n"
                            f"%3\t{DOCUMENTS}/acme/control\tlz49:acme:control\n"
                            f"%6\t{DOCUMENTS}/control\tlz49:control\n"
                            f"%4\t{DOCUMENTS}/other/web\tlz49:other:web\n"
                            f"%5\t{DOCUMENTS}/acme/web\tgz44:acme:web\n"
                            f"%8\t{DOCUMENTS}/acme/docs\tlz49:acme:docs:extra\n")
WEB = agents.Agent(ACME, "web", "%7")


class ScopeTest(unittest.TestCase):
    def test_machine_control_manages_org_controls(self) -> None:
        self.assertEqual(agents.control_scope(DOCUMENTS / "control", HOME, "lz49"),
                         MACHINE)

    def test_org_control_manages_its_org_projects(self) -> None:
        self.assertEqual(agents.control_scope(DOCUMENTS / "acme/control", HOME, "lz49"),
                         ACME)

    def test_other_folders_are_refused(self) -> None:
        for repository in (DOCUMENTS / "acme/web", DOCUMENTS / "acme/x/control",
                           HOME / "control", DOCUMENTS / "control/control"):
            with self.subTest(repository=repository):
                with self.assertRaises(ValueError):
                    agents.control_scope(repository, HOME, "lz49")

    def test_slug_gives_the_agent_name(self) -> None:
        self.assertEqual(MACHINE.name("acme"), "lz49:acme:control")
        self.assertEqual(ACME.name("web"), "lz49:acme:web")
        self.assertEqual(agents.OrgControl("lz49", DOCUMENTS / "AppBaoBao").name("web"),
                         "lz49:appbaobao:web")

    def test_agent_folders_give_their_slug(self) -> None:
        for scope, folder, slug in ((ACME, "acme/web", "web"),
                                    (ACME, "acme/AppBaoBao.com", "appbaobao.com"),
                                    (MACHINE, "AppBaoBao/control", "appbaobao"),
                                    (MACHINE, "acme/control", "acme")):
            with self.subTest(folder=folder):
                self.assertEqual(scope.slug_at(DOCUMENTS / folder), slug)

    def test_folders_outside_the_scope_give_no_slug(self) -> None:
        for scope, folder in ((ACME, "other/web"), (ACME, "acme"), (ACME, "acme/web/sub"),
                              (MACHINE, "control"), (MACHINE, "acme/web")):
            with self.subTest(folder=folder):
                self.assertIsNone(scope.slug_at(DOCUMENTS / folder))


class SlugTest(unittest.TestCase):
    """Folder names normalize to agent slugs; see docs/spec/control.md "Records"."""

    def test_folder_names_lowercase_and_dash_other_characters(self) -> None:
        for folder, slug in (("web", "web"), ("api-v2", "api-v2"),
                             ("AppBaoBao.com", "appbaobao.com"), ("my_site", "my_site"),
                             ("my site", "my-site"), ("a:b|c", "a-b-c"),
                             ("-web", "-web")):
            with self.subTest(folder=folder):
                self.assertEqual(agents.slug_of(folder), slug)


class FindAgentTest(unittest.TestCase):
    def test_the_one_tagged_pane_is_found(self) -> None:
        self.assertEqual(agents.find_agent(ACME, "web", PANES), WEB)
        self.assertEqual(agents.find_agent(ACME, "api_v2", PANES),
                         agents.Agent(ACME, "api_v2", "%9"))
        self.assertEqual(agents.find_agent(MACHINE, "acme", PANES),
                         agents.Agent(MACHINE, "acme", "%3"))

    def test_untagged_agent_is_refused_with_the_tagging_command(self) -> None:
        with self.assertRaisesRegex(
                ValueError, "^docs: no pane is tagged @agent lz49:acme:docs; tag the "
                            "agent's pane with `tmux set-option -p -t <pane> @agent "
                            "lz49:acme:docs`$"):
            agents.find_agent(ACME, "docs", PANES)

    def test_name_on_several_panes_is_refused_naming_them(self) -> None:
        doubled = PANES + agents.parse_tagged(f"%12\t{DOCUMENTS}/acme/Web\t"
                                              "lz49:acme:web\n")
        with self.assertRaisesRegex(ValueError, "^web: .*%7.*%12"):
            agents.find_agent(ACME, "web", doubled)

    def test_slugs_that_are_not_managed_agents_are_refused(self) -> None:
        for slug in ("", "Web", "../web", "web:x", "my site", ".", "..", "control"):
            with self.subTest(slug=slug):
                with self.assertRaisesRegex(ValueError, "not a slug"):
                    agents.find_agent(ACME, slug, PANES)


class ListingTest(unittest.TestCase):
    def test_org_control_lists_its_tagged_projects(self) -> None:
        self.assertEqual(agents.listing(ACME, PANES),
                         f"web\t%7\t{DOCUMENTS}/acme/web\n"
                         f"api_v2\t%9\t{DOCUMENTS}/acme/API_v2\n")

    def test_machine_control_lists_its_tagged_org_controls(self) -> None:
        self.assertEqual(agents.listing(MACHINE, PANES),
                         f"acme\t%3\t{DOCUMENTS}/acme/control\n")


class PaneTest(unittest.TestCase):
    def test_live_pane_in_the_agent_folder_returns_its_shell_pid(self) -> None:
        self.assertEqual(agents.check_pane(WEB, f"{DOCUMENTS}/acme/web\t0\t4100\n"), 4100)
        self.assertEqual(agents.check_pane(agents.Agent(ACME, "appbaobao.com", "%7"),
                                           f"{DOCUMENTS}/acme/AppBaoBao.com\t0\t4100\n"),
                         4100)

    def test_mismatched_panes_are_refused(self) -> None:
        for info in (f"{DOCUMENTS}/acme/web\t1\t4100", f"{DOCUMENTS}/acme/api\t0\t4100",
                     f"{DOCUMENTS}/other/web\t0\t4100",
                     f"{DOCUMENTS}/acme/web/sub\t0\t4100"):
            with self.subTest(info=info):
                with self.assertRaises(ValueError):
                    agents.check_pane(WEB, info)

    def test_pane_someone_is_viewing_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            agents.check_unwatched(WEB, agents.parse_clients("%2\t100\n%7\t100\n"))
        agents.check_unwatched(WEB, agents.parse_clients("%2\t100\n%17\t100\n"))


class OwnAgentTest(unittest.TestCase):
    """An agent at any level renames its own session; see docs/spec/control.md "Script"."""

    def test_each_level_gets_its_name_from_its_folder(self) -> None:
        for folder, name in (("control", "lz49:control"),
                             ("AppBaoBao/control", "lz49:appbaobao:control"),
                             ("acme/API_v2", "lz49:acme:api_v2")):
            with self.subTest(folder=folder):
                entry = agents.own_agent(DOCUMENTS, "lz49", DOCUMENTS / folder, "%7")
                self.assertEqual(entry.name, name)
                self.assertEqual(entry.pane, "%7")

    def test_own_pane_passes_the_folder_check(self) -> None:
        entry = agents.own_agent(DOCUMENTS, "lz49", DOCUMENTS / "control", "%6")
        self.assertEqual(agents.check_pane(entry, f"{DOCUMENTS}/control\t0\t4100\n"), 4100)

    def test_folders_of_no_agent_are_refused(self) -> None:
        for folder in (HOME, DOCUMENTS, DOCUMENTS / "acme", DOCUMENTS / "acme/web/sub",
                       DOCUMENTS / "control/sub"):
            with self.subTest(folder=folder):
                with self.assertRaisesRegex(ValueError, "no agent"):
                    agents.own_agent(DOCUMENTS, "lz49", folder, "%7")

    def test_viewing_the_own_pane_without_typing_passes(self) -> None:
        agents.check_not_typing(WEB, agents.parse_clients("%7\t99\n%2\t100\n"), 100)

    def test_typing_in_the_own_pane_is_refused(self) -> None:
        for activity in (100, 101):
            with self.subTest(activity=activity):
                with self.assertRaisesRegex(ValueError, "typing"):
                    agents.check_not_typing(
                        WEB, agents.parse_clients(f"%7\t{activity}\n"), 100)


class SeatTest(unittest.TestCase):
    """`start` takes a slug and works out folder, tag and window name; see
    docs/spec/control.md "Script"."""

    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.documents = Path(directory.name)
        for folder in ("control", "acme/control", "acme/API v2", "AppBaoBao/control",
                       "other/web"):
            (self.documents / folder).mkdir(parents=True)

    def test_slug_gives_the_folder_name_and_window(self) -> None:
        machine = agents.MachineControl("lz49", self.documents)
        acme = agents.OrgControl("lz49", self.documents / "acme")
        for scope, slug, folder, name, window in (
                (machine, "appbaobao", "AppBaoBao/control", "lz49:appbaobao:control",
                 "appbaobao:control"),
                (acme, "api-v2", "acme/API v2", "lz49:acme:api-v2", "acme:api-v2")):
            with self.subTest(slug=slug):
                seat = agents.find_seat(scope, slug)
                self.assertEqual((seat.folder, seat.name, seat.window),
                                 (self.documents / folder, name, window))

    def test_slug_of_no_folder_is_refused(self) -> None:
        machine = agents.MachineControl("lz49", self.documents)
        for slug in ("other", "nobody", "control", ""):
            with self.subTest(slug=slug):
                with self.assertRaises(ValueError):
                    agents.find_seat(machine, slug)

    def test_slug_of_several_folders_is_refused_naming_them(self) -> None:
        (self.documents / "acme/api-v2").mkdir()
        with self.assertRaisesRegex(ValueError, "API v2.*api-v2|api-v2.*API v2"):
            agents.find_seat(agents.OrgControl("lz49", self.documents / "acme"), "api-v2")

    def test_control_above_is_one_level_up(self) -> None:
        for folder, above, window in (("acme/web", "acme/control", "acme:control"),
                                      ("acme/control", "control", "control")):
            with self.subTest(folder=folder):
                agent = agents.own_agent(DOCUMENTS, "lz49", DOCUMENTS / folder, "%7")
                seat = agents.control_above(DOCUMENTS, agent)
                self.assertEqual((seat.folder, seat.window), (DOCUMENTS / above, window))

    def test_machine_control_has_no_control_above(self) -> None:
        agent = agents.own_agent(DOCUMENTS, "lz49", DOCUMENTS / "control", "%6")
        with self.assertRaisesRegex(ValueError, "no control above"):
            agents.control_above(DOCUMENTS, agent)


class StartTest(unittest.TestCase):
    """The new pane is found by what it is, never by what `tmux new-window` prints."""

    SEAT = agents.Seat(ACME, "docs", DOCUMENTS / "acme/docs")

    def test_the_new_pane_is_told_from_older_and_unrelated_ones(self) -> None:
        after = agents.parse_opened(f"%1\tacme:docs\t{DOCUMENTS}/acme/docs\n"
                                    f"%20\tacme:web\t{DOCUMENTS}/acme/web\n"
                                    f"%21\tacme:docs\t{DOCUMENTS}/acme/docs\n"
                                    f"%22\tacme:docs\t{HOME}\n")
        self.assertEqual(agents.new_pane(self.SEAT, {"%1"}, after, ""), "%21")

    def test_no_new_pane_is_refused_with_what_tmux_said(self) -> None:
        after = agents.parse_opened(f"%1\tacme:docs\t{DOCUMENTS}/acme/docs\n")
        with self.assertRaisesRegex(ValueError, "docs: .*nothing was typed.*no space"):
            agents.new_pane(self.SEAT, {"%1"}, after, "no space for a new pane")

    def test_agent_with_a_tagged_pane_is_not_started_again(self) -> None:
        with self.assertRaisesRegex(ValueError, "^web: .*%7"):
            agents.check_not_started(agents.Seat(ACME, "web", DOCUMENTS / "acme/web"),
                                     PANES)
        agents.check_not_started(self.SEAT, PANES)

    def test_start_command_must_be_one_printed_line(self) -> None:
        for command in ("", "  ", "ace\nrm x", "a\tb"):
            with self.subTest(command=command):
                with self.assertRaisesRegex(ValueError, "--command"):
                    agents.check_start_command(command)
        agents.check_start_command("ace new")


class ForegroundTest(unittest.TestCase):
    def test_shell_holds_foreground_when_it_leads_the_terminal_group(self) -> None:
        self.assertTrue(agents.shell_holds_foreground(4100, " 4100\n"))

    def test_program_holds_foreground_when_another_group_leads(self) -> None:
        self.assertFalse(agents.shell_holds_foreground(4100, " 4188\n"))


class DraftTest(unittest.TestCase):
    """A paste joins whatever the agent's prompt already holds; see docs/spec/control.md
    "Script"."""

    def test_empty_prompts_pass(self) -> None:
        for line, cursor_x in (("❯", 2), ("│ >                        │", 4),
                               ("› Ask Codex to do anything", 2), ("", 0)):
            with self.subTest(line=line):
                agents.check_no_draft(WEB, cursor_x, line)

    def test_prompt_holding_typed_input_is_refused(self) -> None:
        for line, cursor_x in (("❯ fix the login bug", 19), ("│ > hello        │", 9),
                               ("❯ 42", 4), ("› ok Ask Codex", 4)):
            with self.subTest(line=line):
                with self.assertRaisesRegex(ValueError, "typed input"):
                    agents.check_no_draft(WEB, cursor_x, line)


class ClearRecordTest(unittest.TestCase):
    NOW = datetime(2026, 11, 5, 9, 30, tzinfo=timezone.utc)

    UNPRINTABLE = ("", "   ", "engram #1\n/exit", "a\tb", "engram\x1b[2J")

    def test_record_names_time_agent_kind_and_detail(self) -> None:
        for kind, detail in (("saved", "engram acme-web #412"),
                             ("wind-down", "engram acme-web #413"),
                             ("forced", "chakrit: 'clear web, no save'")):
            with self.subTest(kind=kind):
                self.assertEqual(agents.clear_record(self.NOW, WEB, kind, detail),
                                 f"2026-11-05T09:30:00+00:00\tweb\t{kind}\t{detail}\n")

    def test_detail_must_be_one_printed_line(self) -> None:
        for kind, hint in (("saved", "--saved"), ("wind-down", "--saved"),
                           ("forced", "--ruling")):
            for detail in self.UNPRINTABLE:
                with self.subTest(kind=kind, detail=detail):
                    with self.assertRaisesRegex(ValueError, hint):
                        agents.clear_record(self.NOW, WEB, kind, detail)


class InspectionTest(unittest.TestCase):
    """`send` refuses a pane that printed since the control's last `inspect`."""

    SEEN = {"web": agents.Inspection("%7", 1762594200)}

    def test_inspections_round_trip_one_line_per_slug(self) -> None:
        text = "api-v2\t%9\t1762594100\nweb\t%7\t1762594200\nx.com\t%2\t1762594300\n"
        parsed = agents.parse_inspections(text)

        self.assertEqual(parsed, {"api-v2": agents.Inspection("%9", 1762594100),
                                  "web": agents.Inspection("%7", 1762594200),
                                  "x.com": agents.Inspection("%2", 1762594300)})
        self.assertEqual(agents.inspections_text(parsed), text)

    def test_malformed_inspection_lines_are_refused(self) -> None:
        for line in ("web\t%7", "web\t@3\t1762594200", "Web\t%7\t1762594200",
                     "web\t%7\tnow", "web\t%7\t-1", "web\t%7\t1\textra"):
            with self.subTest(line=line):
                with self.assertRaisesRegex(ValueError, agents.INSPECTIONS):
                    agents.parse_inspections(line + "\n")

    def test_output_time_must_be_a_tmux_timestamp(self) -> None:
        self.assertEqual(agents.parse_output_time(WEB, "1762594200\n"), 1762594200)
        for text in ("", "\n", "soon\n", "-5\n"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    agents.parse_output_time(WEB, text)

    def test_pane_quiet_since_its_inspect_passes(self) -> None:
        for output_time in (1762594100, 1762594200):
            with self.subTest(output_time=output_time):
                agents.check_inspected(WEB, self.SEEN, output_time)

    def test_pane_never_inspected_is_refused(self) -> None:
        for seen in ({}, {"api-v2": agents.Inspection("%9", 1762594200)},
                     {"web": agents.Inspection("%12", 1762594200)}):
            with self.subTest(seen=seen):
                with self.assertRaisesRegex(ValueError, "inspect web.*retry"):
                    agents.check_inspected(WEB, seen, 1762594200)

    def test_pane_that_printed_since_its_inspect_is_refused(self) -> None:
        with self.assertRaisesRegex(ValueError, "printed since.*inspect web again.*retry"):
            agents.check_inspected(WEB, self.SEEN, 1762594201)


if __name__ == "__main__":
    unittest.main()
