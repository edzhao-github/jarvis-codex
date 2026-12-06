#!/usr/bin/env python3
"""创建独立、全虚构的课堂工作区；不读取或复制个人 Wiki。"""
import argparse
from datetime import date
from pathlib import Path
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path, help='尚不存在的工作目录')
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[2]
    helpers = [repo / '记忆/scripts' / name for name in ('lint.py', 'qmd')]
    for source in helpers:
        if not source.is_file():
            parser.error(f'缺少维护脚本：{source}；请在完整项目中运行')
    destination = args.destination.expanduser().absolute()
    try:
        destination.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        parser.error(f'拒绝覆盖已存在目录：{destination}')
    memory = destination / '记忆'
    pages = {
        'index.md': ('wiki-index', '# 教学 Wiki\n\n全部内容均为虚构练习数据，不是学员真实档案。\n\n## 设定与档案\n- [喵维斯设定](喵维斯设定.md)\n- [用户档案索引](用户档案索引.md)\n\n## 知识入口\n- [个人与家庭档案](家庭日常/个人与家庭档案.md)\n- [已确认偏好](管家记忆/已确认偏好.md)\n- [工作档案](工作/工作档案.md)\n- [练习设备](物品与设备/练习设备.md)\n- [课程练习](学习/课程练习.md)\n- [待办与维护](待办与维护.md)\n'),
        '喵维斯设定.md': ('assistant-settings', '# 教学助手设定\n\n友好、简洁、诚实。遇到含糊要求先讨论；未执行的任务不能声称已经完成。虚构练习数据不应当作真人事实。\n'),
        '用户档案索引.md': ('profile-index', '# 教学档案索引\n\n这是虚构课堂资料。\n\n## Wiki 查阅入口\n- [个人与家庭档案](家庭日常/个人与家庭档案.md)\n- [已确认偏好](管家记忆/已确认偏好.md)\n- [工作档案](工作/工作档案.md)\n\n## 记录规则\n仅记录用户明确确认的长期事实。推测、临时状态与第三方资料不得写成用户事实。课堂样例保留虚构标识。\n'),
        '家庭日常/个人与家庭档案.md': ('user-profile', '# 虚构家庭档案\n\n## 关于我\n虚构人物：练习员。\n\n## 我的宠物\n课堂虚构猫名为“小齿轮”。\n\n## 生活\n暂无其他已确认信息。\n'),
        '管家记忆/已确认偏好.md': ('user-profile', '# 虚构偏好\n\n## 我的偏好\n虚构练习员希望先看简短结论，再按需要展开。\n'),
        '工作/工作档案.md': ('user-profile', '# 虚构工作档案\n\n## 工作\n虚构练习员正在学习搭建语音助手。\n'),
        '物品与设备/练习设备.md': ('equipment', '# 虚构练习设备\n\n课堂练习灯编号为 DEMO-01，维护说明为每次实验前检查连接。此设备并不存在。\n'),
        '学习/课程练习.md': ('learning', '# 课程练习\n\n先完成一次聊天，再在测试目录创建文件并读取核对。\n'),
        '待办与维护.md': ('maintenance-index', '# 待办与维护\n\n当前没有真实待办。\n\n- [模板](维护/模板.md)\n- [维护日志](维护/log.md)\n'),
        '维护/模板.md': ('template', '# 页面模板说明\n\n新页面需要 type、date、正文和首页入口链接；引用来源应能追溯。\n'),
        '维护/log.md': ('maintenance-log', '# 维护日志\n\n已创建全虚构的教学工作区。\n'),
    }
    for relative, (kind, body) in pages.items():
        target = memory / 'wiki' / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        excluded = 'graph-excluded: true\n' if relative.startswith('维护/') else ''
        target.write_text(f'---\ntype: {kind}\ndate: {date.today().isoformat()}\n{excluded}---\n\n{body}', encoding='utf-8')
    for relative in ('raw', 'scripts', 'wiki/健康', 'wiki/维护/报告'):
        (memory / relative).mkdir(parents=True, exist_ok=True)
    for source in helpers:
        shutil.copyfile(source, memory / 'scripts' / source.name)
    (memory / 'scripts/qmd').chmod(0o755)
    (memory / '.wiki-read-mode').write_text('wiki\n', encoding='utf-8')
    (destination / '测试目录').mkdir()
    (destination / 'README.md').write_text('# 教学工作区\n\n所有初始资料均为虚构数据。未安装依赖、未写入 API Key、未启用应用权限。请按教材配置依赖，并在应用中选择本目录。\n', encoding='utf-8')
    print(f'已创建教学工作区：{destination}')
    print('下一步：按教材安装 PyYAML 并执行记忆/scripts/lint.py；再配置 QMD。')


if __name__ == '__main__':
    main()
