-- Map the book's fenced-div classes to LaTeX tcolorbox environments.
-- Used for the PDF build only; the EPUB keeps the <div class="..."> and styles with CSS.
local envs = { terms = true, question = true, tip = true, security = true, exam = true, note = true }

function Div(el)
  for _, c in ipairs(el.classes) do
    if envs[c] then
      local out = pandoc.List()
      out:insert(pandoc.RawBlock('latex', '\\begin{' .. c .. '}'))
      out:extend(el.content)
      out:insert(pandoc.RawBlock('latex', '\\end{' .. c .. '}'))
      return out
    end
  end
  return nil
end

-- Let long inline code (property names, table.field paths) break at dots and underscores in PDF.
function Code(el)
  if not FORMAT:match('latex') or #el.text < 24 then return nil end
  local tex = pandoc.write(pandoc.Pandoc({pandoc.Plain({el})}), 'latex')
  tex = tex:gsub('%s+$', '')
  tex = tex:gsub('%.', '.\\allowbreak{}')
  tex = tex:gsub('\\_', '\\_\\allowbreak{}')
  return pandoc.RawInline('latex', tex)
end
