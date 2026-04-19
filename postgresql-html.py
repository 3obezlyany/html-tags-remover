import re
import psycopg2


conn = psycopg2.connect(
    dbname="your_db_name",
    user="your_user",
    password="your_password",
    host="localhost",
    port="5432"
)

html_tags = [
    '!DOCTYPE', 'a', 'abbr', 'address', 'area', 'article', 'aside', 'audio', 
    'b', 'base', 'bdi', 'bdo', 'blockquote', 'body', 'br', 'button', 
    'canvas', 'caption', 'cite', 'code', 'col', 'colgroup', 'data', 'datalist',
    'dd', 'del', 'details', 'dfn', 'dialog', 'div', 'dl', 'dt', 'em', 'embed',
    'fieldset', 'figcaption', 'figure', 'footer', 'form', 'h1', 'h2', 'h3', 'h4', 'h5','h6', 
    'head', 'header', 'hr', 'html', 'i', 'iframe', 'img', 'input', 'ins', 'kbd', 'label', 'legend',
    'li', 'link', 'main', 'map', 'mark', 'meta', 'meter', 'nav', 'noscript', 'object',
    'ol', 'optgroup', 'option', 'output', 'p', 'param', 'picture', 'pre', 'progress', 'q',
    'ruby', 'rb', 'rt', 'rtc', 'rp', 's', 'samp', 'script', 'section', 'select', 'small', 'source',
    'span', 'strong', 'style', 'sub', 'summary', 'sup', 'table', 'tbody', 'td', 'template', 'textarea',
    'tfoot', 'th', 'thead', 'time', 'title', 'tr', 'track', 'u', 'ul', 'var', 'video', 'wbr'
    ]
pattern = r'</?(' + '|'.join(html_tags) + r')( [^>]*?)?>'
cur = conn.cursor()
cur.execute("Select id, html FROM your_table;")
rows = cur.fetchall()
for row_id, html_text in rows:
    new_text = re.sub(pattern, '', html_text)
    cur.execute(
        "UPDATE your_table SET html_column = %s WHERE id = %s;",
        (new_text, row_id)
    )

conn.commit()
cur.close()
conn.close()