# 基于 Schema 的 Kernel 表示与生成 · LaTeX

## 快捷编译

从仓库根目录进入本目录后运行 `latexmk`：

```sh
cd report
latexmk
```

目录内的 `.latexmkrc` 默认使用 XeLaTeX，自动更新 YAML 高亮、重跑目录与交叉引用，然后将 `build/main.pdf` 同步为本目录（`report/`）下的 **`基于 Schema 的 Kernel 表示与生成.pdf`**。没有修改时，不重复编译。

```sh
latexmk -pvc   # 监视正文、样式与图源等依赖，修改后自动重编译
latexmk -g     # 强制重编译（例如修改了高亮脚本后）
latexmk -c     # 清理编译辅助文件，保留 PDF
latexmk -C     # 清理 build 下全部编译产物；保留 report/ 下的中文名分发 PDF
```

请先进入 `report/` 再执行，确保 `.latexmkrc` 被读取。

## 编辑入口

- `body.tex`：正文与 YAML 代码块，直接修改此文件即可。章节编号自动生成，交叉引用使用 `\label` / `\ref`。
- `main.tex`：字体、颜色、封面、标题、代码框和页面版式。
- `diagrams/`：原生 TikZ 图源（正文在用 14 张，编号清单与停用图说明见 [diagrams/README.md](diagrams/README.md)）。
- `assets/`：正文引用的图片；`fonts/`：本报告使用的字体。
- `scripts/`：
  - `compile_xelatex.py`、`publish_pdf.py`：由 `.latexmkrc` 调用，分别负责编译前刷新高亮、编译后同步分发 PDF；
  - `highlight_yaml.py`：YAML 高亮配色与词法处理；
  - `plot_fitness_landscape.py`：生成 `assets/fitness_landscape.png`（`python3 scripts/plot_fitness_landscape.py assets/fitness_landscape.png`）。
- `old/`：原 Markdown 稿、旧 PPT、早期配图，以及已停用的 Markdown 转换、旧构建脚本和基于 Markdown 的核对工具，仅作存档。

`body-highlighted.tex` 和 `yaml-style.tex` 是自动生成文件，不要手工修改；删除后 `latexmk` 会重新生成。高亮使用 Pygments，逐字符核对代码内容，不需要 LaTeX shell-escape。行内标识使用 Alibaba Sans 并继承所在位置的字号/字重；代码块使用 DejaVu Sans Mono。

## 环境与依赖

- **TeX 环境：** 安装 TeX Live 或 MacTeX（含 `xelatex`、`latexmk`）即可编译。`.latexmkrc` 会优先检测便携目录 `~/.local/share/kernel-schema-texlive`，不存在时使用系统 `PATH`；若采用 `~/.local/bin` 软链便携环境，可在新终端执行 `export PATH="$HOME/.local/bin:$PATH"`。
- **Python 3 依赖：** 编译正文需要 `pygments`；重新生成适应性景观图（`scripts/plot_fitness_landscape.py`）另需 `matplotlib`、`numpy` 与 `scipy`。
- **随附资源：** 必要字体与图片已本地收齐（DejaVu 字体许可见 `fonts/LICENSE_DEJAVU`），仅阅读随附 PDF 无需安装编译工具。
