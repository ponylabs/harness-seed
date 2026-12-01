"""验证 Harness Seed 分发内容与派生项目的验证交接。"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SEED_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SEED_ROOT / 'scripts'))
from check_harness import REQUIRED_DOCUMENTS, check, inline_targets, prose_lines

# 只列模板随附的入口，不从派生项目的整个 skills 目录推断模板所有权。
# 新增、移除或更名模板自带 Skill 时，同步此清单及根路由。
BUNDLED_SKILLS = (
    'seek-agent-experience',
    'seek-code-review',
    'seek-create-upgrade-guide',
    'seek-doc',
    'seek-error-handling',
    'seek-find-simplifications',
    'seek-initialize',
    'seek-merging-stacked-prs',
    'seek-notes',
    'seek-pr-description',
    'seek-prose',
    'seek-record-browser-gif',
    'seek-responsive-ui',
    'seek-speed-up-perf',
    'seek-test-reliability',
    'seek-translate-docs',
    'seek-trim-cot-leakage',
    'seek-ui',
    'seek-verify',
)


def bundled_skill_errors(root):
    """模板入口完整性；其他 Skill 的通用格式仍由实际检查器验证。"""
    errors = []
    routing = (root / 'AGENTS.md').read_text(encoding='utf-8')
    targets = {Path(target) for line in prose_lines(routing) for target in inline_targets(line)}
    for name in BUNDLED_SKILLS:
        skill = root / '.agents/skills' / name / 'SKILL.md'
        if not name.startswith('seek-'):
            errors.append(f'{name}: 模板自带名称必须以 seek- 开头')
        if not skill.is_file():
            errors.append(f'{name}: 缺少模板自带入口')
            continue
        parts = skill.read_text(encoding='utf-8').split('---', 2)
        if len(parts) < 3 or f'name: {name}' not in parts[1].splitlines():
            errors.append(f'{name}: name 与模板自带名称不一致')
        if skill.relative_to(root) not in targets:
            errors.append(f'{name}: 缺少根路由')
    return errors


class BundledSkillNames(unittest.TestCase):
    """检查模板自带入口；不限制派生项目自建 Skill 的命名。"""

    def test_bundled_names_and_routes(self):
        self.assertEqual(bundled_skill_errors(SEED_ROOT), [])

    def test_translation_remains_manual(self):
        skill = SEED_ROOT / '.agents/skills/seek-translate-docs/SKILL.md'
        metadata = skill.read_text(encoding='utf-8').split('---', 2)[1]
        self.assertIn('disable-model-invocation: true', metadata.splitlines())
        self.assertIn('user-invocable: true', metadata.splitlines())


class BundledSkillScope(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        routes = [f'[{name}](.agents/skills/{name}/SKILL.md)' for name in BUNDLED_SKILLS]
        (self.root / 'AGENTS.md').write_text('\n'.join(routes) + '\n', encoding='utf-8')
        for name in BUNDLED_SKILLS:
            skill = self.root / '.agents/skills' / name / 'SKILL.md'
            skill.parent.mkdir(parents=True)
            skill.write_text(f'---\nname: {name}\ndescription: 模板入口。\n---\n', encoding='utf-8')
        for path in REQUIRED_DOCUMENTS:
            document = self.root / path
            if not document.exists():
                document.parent.mkdir(parents=True, exist_ok=True)
                document.write_text('# 派生项目\n', encoding='utf-8')

    def test_custom_skills_do_not_expand_bundled_scope(self):
        for name in ('import-quotes', 'seek-business-import'):
            skill = self.root / '.agents/skills' / name / 'SKILL.md'
            skill.parent.mkdir(exist_ok=True)
            skill.write_text(f'---\nname: {name}\ndescription: 导入业务数据。\n---\n', encoding='utf-8')
        self.assertEqual(bundled_skill_errors(self.root), [])

    def test_renamed_bundled_skill_is_not_silently_excluded(self):
        skills = self.root / '.agents/skills'
        (skills / 'seek-doc').rename(skills / 'project-doc')
        self.assertTrue(any('seek-doc' in error for error in bundled_skill_errors(self.root)))

    def test_missing_bundled_skill_is_rejected(self):
        (self.root / '.agents/skills/seek-doc/SKILL.md').unlink()
        self.assertTrue(any('seek-doc' in error for error in bundled_skill_errors(self.root)))

    def test_wrong_bundled_metadata_is_rejected(self):
        skill = self.root / '.agents/skills/seek-doc/SKILL.md'
        skill.write_text(skill.read_text(encoding='utf-8').replace('name: seek-doc', 'name: project-doc'), encoding='utf-8')
        self.assertTrue(any('seek-doc' in error for error in bundled_skill_errors(self.root)))

    def test_missing_bundled_route_is_rejected(self):
        routing = self.root / 'AGENTS.md'
        text = routing.read_text(encoding='utf-8')
        link = '[seek-doc](.agents/skills/seek-doc/SKILL.md)'
        routing.write_text(text.replace(link, f'seek-doc\n```md\n{link}\n```'), encoding='utf-8')
        self.assertEqual(bundled_skill_errors(self.root), ['seek-doc: 缺少根路由'])

    def test_downstream_can_keep_provenance_when_omitting_a_skill(self):
        for path in ('docs/upstream-mapping.md', 'THIRD_PARTY_NOTICES.md'):
            shutil.copy2(SEED_ROOT / path, self.root / path)
        shutil.copytree(SEED_ROOT / 'LICENSES', self.root / 'LICENSES')

        name = 'seek-merging-stacked-prs'
        shutil.rmtree(self.root / '.agents/skills' / name)
        entry = self.root / 'AGENTS.md'
        routes = entry.read_text(encoding='utf-8').splitlines(keepends=True)
        entry.write_text(''.join(line for line in routes if name not in line), encoding='utf-8')

        self.assertEqual(check(self.root), [])
        self.assertEqual(bundled_skill_errors(self.root), [f'{name}: 缺少模板自带入口'])

    def test_retired_initialization_route_exits_project_checks(self):
        for path in ('scripts/check_harness.py', 'tests/test_check_harness.py', 'tests/seed_distribution.py'):
            destination = self.root / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(SEED_ROOT / path, destination, follow_symlinks=False)

        entry = self.root / 'AGENTS.md'
        lines = entry.read_text(encoding='utf-8').splitlines(keepends=True)
        entry.write_text(''.join(line for line in lines if 'seek-initialize' not in line), encoding='utf-8')
        for command in (['scripts/check_harness.py'], ['-m', 'unittest', 'discover', '-s', 'tests']):
            result = subprocess.run([sys.executable, *command], cwd=self.root, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

        release = subprocess.run(
            [sys.executable, 'tests/seed_distribution.py', 'BundledSkillNames.test_bundled_names_and_routes'],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertNotEqual(release.returncode, 0)
        self.assertIn('seek-initialize: 缺少根路由', release.stderr)


if __name__ == '__main__':
    unittest.main()
