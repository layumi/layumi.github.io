#!/usr/bin/env python
# coding: utf-8

# # Publications markdown generator for academicpages
# 
# Takes a set of bibtex of publications and converts them for use with [academicpages.github.io](academicpages.github.io). This is an interactive Jupyter notebook ([see more info here](http://jupyter-notebook-beginner-guide.readthedocs.io/en/latest/what_is_jupyter.html)). 
# 
# The core python code is also in `pubsFromBibs.py`. 
# Run either from the `markdown_generator` folder after replacing updating the publist dictionary with:
# * bib file names
# * specific venue keys based on your bib file preferences
# * any specific pre-text for specific files
# * Collection Name (future feature)
# 
# TODO: Make this work with other databases of citations, 
# TODO: Merge this with the existing TSV parsing solution


from pybtex.database.input import bibtex
import pybtex.database.input.bibtex 
from plain_text import to_plain_text
from time import strptime
from VenueNorm import normalize_venue, check_venue
import string
import html
import os
import shutil
import subprocess
import sys


def get_git_date(fname):
    """Last commit date (YYYY-MM-DD) of a tracked file, or '' if never committed."""
    try:
        return subprocess.run(["git", "log", "-1", "--format=%cs", "--", fname],
                              capture_output=True, text=True,
                              cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
    except Exception:
        return ""
import re
from keybert import KeyBERT

kw_model = KeyBERT(model='all-MiniLM-L6-v2')

def extract_keywords_bert(title, max_keywords=3):
    keywords = kw_model.extract_keywords(
        title, 
        keyphrase_ngram_range=(1, 3),  # 1-3
        top_n=max_keywords,
        diversity=0.5  # diversity
    )
    result = ""
    for kw in keywords:
        result +=kw[0]+', '
    return result

# --- 生成目录重置 + 安全护栏 -------------------------------------------------
# 这一步会清空 _publications/_authors/_tag/_funding，然后用 bib 重建。
# 唯一需要跨清理保住的派生数据是 og_image（分享图路径，由 scripts/make_teasers.py
# 写进每篇 md）：清空前按 permalink 记下来、重建时写回，新论文在末尾补生成。
# 旧写法是 `os.system('rm -r ../_publications/*')`：如果工作目录不是
# markdown_generator/，`../` 会指向仓库之外，等于删别人的东西。所以先把工作目录
# 锁定到本文件所在目录，并确认那里确实是本站仓库。
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
if os.path.basename(_HERE) != 'markdown_generator' or not os.path.isfile(os.path.join(_ROOT, '_config.yml')):
    sys.exit('❌ 请从本站仓库的 markdown_generator/ 目录运行（会自动锁定路径）：\n'
             '   cd markdown_generator && python3 pubsFromBib.py')
os.chdir(_HERE)


def snapshot_og_images():
    """清空前记下每篇论文已有的 og_image（permalink -> 图片路径）。

    og_image 是 scripts/make_teasers.py 生成的分享图路径，写在 md 的 permalink 行后。
    重建 _publications/ 会把它抹掉，而旧论文的图不必重新渲染，所以先把旧值
    按 permalink 存下来，重建时原样写回；新论文（没有旧值）由文件末尾补生成。
    """
    snap = {}
    pub_dir = os.path.join(_ROOT, '_publications')
    if not os.path.isdir(pub_dir):
        return snap
    for name in os.listdir(pub_dir):
        if not name.endswith('.md'):
            continue
        try:
            text = open(os.path.join(pub_dir, name), encoding='utf-8').read()
        except Exception:
            continue
        perm = re.search(r'^permalink:\s*(\S+)', text, re.M)
        og = re.search(r'^og_image:\s*(.+)$', text, re.M)
        if perm and og:
            snap[perm.group(1).strip()] = og.group(1).strip().strip("'\"")
    return snap


_prev_og_image = snapshot_og_images()
print(f'   记住 {len(_prev_og_image)} 篇已有 og_image，重建后写回')

GENERATED_DIRS = ('_publications', '_authors', '_tag', '_funding')
for _name in GENERATED_DIRS:
    _dir = os.path.join(_ROOT, _name)
    if not os.path.isdir(_dir):
        print(f'   (跳过不存在的目录 {_name})')
        continue
    _n = 0
    for _entry in os.listdir(_dir):
        _p = os.path.join(_dir, _entry)
        if os.path.isdir(_p):
            shutil.rmtree(_p)
        else:
            os.remove(_p)
        _n += 1
    print(f'   清空 {_name}/ （{_n} 项）')
#todo: incorporate different collection types rather than a catch all publications, requires other changes to template
publist = {
    "proceeding": {
        "file" : "proceedings.bib",
        "venuekey": "booktitle",
        "venue-pretext": "",
        "collection" : {"name":"publications",
                        "permalink":"/publication/"}
        
    },
    "journal":{
        "file": "pubs.bib",
        "venuekey" : "journal",
        "venue-pretext" : "",
        "collection" : {"name":"publications",
                        "permalink":"/publication/"}
    } 
}

html_escape_table = {
    "&": "&amp;",
    '"': "&quot;",
    "'": "&apos;"
    }

def html_escape(text):
    """Produce entities within text."""
    return "".join(html_escape_table.get(c,c) for c in text)


coauthor_dict={}
coauthor_dict['yi-yang'] = 'https://zdzheng.xyz/coauthors/yi-yang.jpeg'
coauthor_dict['junhao-zhang'] = 'https://zdzheng.xyz/coauthors/hu-zhang.jpg'  # 2026 改名自 Hu Zhang，沿用旧图名
coauthor_dict['guiyu-zhang'] =   'https://zdzheng.xyz/coauthors/guiyu-zhang.jpeg'
coauthor_dict['hang-yu'] = 'https://zdzheng.xyz/coauthors/hang-yu.jpg'
coauthor_dict['lizi-liao'] = 'https://zdzheng.xyz/coauthors/lizi-liao.jpg'
coauthor_dict['liang-zheng'] = 'https://zdzheng.xyz/coauthors/liang-zheng.jpg'
coauthor_dict['zhun-zhong'] = 'https://zdzheng.xyz/coauthors/zhun-zhong.jpg'
coauthor_dict['zhiding-yu'] = 'https://zdzheng.xyz/coauthors/zhiding-yu.jpeg'
coauthor_dict['xiaodong-yang'] = 'https://zdzheng.xyz/coauthors/xiaodong-yang.jpg'
coauthor_dict['shuyu-yang'] = 'https://zdzheng.xyz/coauthors/shuyu-yang.jpeg'
coauthor_dict['si-liu'] = 'https://zdzheng.xyz/coauthors/si-liu.jpeg'
coauthor_dict['shaofei-huang'] = 'https://zdzheng.xyz/coauthors/shaofei-huang.jpg'
coauthor_dict['yutian-lin'] = 'https://zdzheng.xyz/coauthors/yutian-lin.jpeg'
coauthor_dict['yunchao-wei'] = 'https://zdzheng.xyz/coauthors/yunchao-wei.jpg'
coauthor_dict['tat-seng-chua'] = 'https://zdzheng.xyz/coauthors/tat-seng-chua.jpeg'
coauthor_dict['xiaohan-wang'] = 'https://zdzheng.xyz/coauthors/xiaohan-wang.jpg'
coauthor_dict['tingyu-wang'] = 'https://zdzheng.xyz/coauthors/tingyu-wang.jpeg'
coauthor_dict['xin-yu'] = 'https://zdzheng.xyz/coauthors/xin-yu.jpeg'
coauthor_dict['chuchu-han'] = 'https://zdzheng.xyz/coauthors/chuchu-han.jpg'
coauthor_dict['wei-ji'] = 'https://zdzheng.xyz/coauthors/wei-ji.jpeg'
coauthor_dict['bingwen-hu'] = 'https://zdzheng.xyz/coauthors/bingwen-hu.jpeg'
coauthor_dict['ping-liu'] = 'https://zdzheng.xyz/coauthors/ping-liu.jpeg'
coauthor_dict['yu-wu'] = 'https://zdzheng.xyz/coauthors/yu-wu.jpeg'
coauthor_dict['yaxiong-wang'] = 'https://zdzheng.xyz/coauthors/yaxiong-wang.jpeg'
coauthor_dict['xiaodong-wang'] = 'https://zdzheng.xyz/coauthors/xiaodong-wang.jpg'
coauthor_dict['xuanmeng-zhang'] = 'https://zdzheng.xyz/coauthors/xuanmeng-zhang.jpg'
coauthor_dict['ruijie-quan'] = 'https://zdzheng.xyz/coauthors/ruijie-quan.jpg'
coauthor_dict['qingji-guan'] = 'https://zdzheng.xyz/coauthors/qingji-guan.jpg'
coauthor_dict['mu-chen'] = 'https://zdzheng.xyz/coauthors/mu-chen.jpeg'
coauthor_dict['linchao-zhu'] = 'https://zdzheng.xyz/coauthors/linchao-zhu.jpeg'
coauthor_dict['zhiming-luo'] = 'https://zdzheng.xyz/coauthors/zhiming-luo.jpeg'
coauthor_dict['jinliang-lin'] = 'https://zdzheng.xyz/coauthors/jinliang-lin.jpeg'
coauthor_dict['leigang-qu'] = 'https://zdzheng.xyz/coauthors/leigang-qu.jpeg'
coauthor_dict['yifan-sun'] = 'https://zdzheng.xyz/coauthors/yifan-sun.jpeg'
coauthor_dict['tao-ruan'] = 'https://zdzheng.xyz/coauthors/tao-ruan.jpeg'
coauthor_dict['hao-fei'] = 'https://zdzheng.xyz/coauthors/hao-fei.jpg'
coauthor_dict['shengyu-zhang'] = 'https://zdzheng.xyz/coauthors/shengyu-zhang.jpg'
coauthor_dict['chenggang-yan'] = 'https://zdzheng.xyz/coauthors/chenggang-yan.jpg'
coauthor_dict['shaozi-li'] = 'https://zdzheng.xyz/coauthors/shaozi-li.jpg'
coauthor_dict['mingwu-ren'] = 'https://zdzheng.xyz/coauthors/mingwu-ren.jpeg'
coauthor_dict['qiang-wu'] = 'https://zdzheng.xyz/coauthors/qiang-wu.jpg'
coauthor_dict['yang-he'] = 'https://zdzheng.xyz/coauthors/yang-he.jpg'
coauthor_dict['hongxia-yang'] = 'https://zdzheng.xyz/coauthors/hongxia-yang.jpeg'
coauthor_dict['shuai-bai'] = 'https://zdzheng.xyz/coauthors/shuai-bai.jpeg'
coauthor_dict['chang-zhou'] = 'https://zdzheng.xyz/coauthors/chang-zhou.jpeg'
coauthor_dict['errui-ding'] = 'https://zdzheng.xyz/coauthors/errui-ding.jpeg'
coauthor_dict['nenggan-zheng'] = 'https://zdzheng.xyz/coauthors/nenggan-zheng.jpg'

# ⚠ 目前不生效：作者页用的 coname 在第 325 行被 .lower() 过，而这里的键都是首字母大写，
#   所以下面第 345 行的 `if coname in aff_dict` 永远为假 —— 这 15 条机构一条都没进过输出
#   （实测 _authors/*.md 里 <i> 出现 0 次）。要启用必须三处一起改：
#     ① 键统一成小写；② 判定处用未 lower 的值或统一 lower；
#     ③ _layouts/single.html 把 <i> 挪到 <ul class="author-pub-list"> 外面，
#        否则 <i> 会落在 <ul> 里，是无效 HTML。
# 同一人改过名的映射：bib 里保留论文发表时的旧名（显示与 citation 都用它），
# 但作者页文件、作者页标题、以及页面上那个超链接统一指向现名。
# key / value 都是 (first, last)。未命中的作者原样输出，行为不变。
AUTHOR_ALIAS = {
    ('Hu', 'Zhang'): ('Junhao', 'Zhang'),   # 2026 改名
}

# 同一项目的不同编号统一到任务书编号，避免 _funding/ 下多出一个页面。
# SBZ20250900116 = 申请书编号，BZ2025029 = 任务书编号（以任务书为准，只保留 /funding/BZ2025029）。
# 注意：该项目的 4 篇论文（FANet TIP'26、Generating Attribution Reports ACL'26、
# Pretrain-then-Adapt SIGIR'26、Rigi TIP'26）PDF 致谢里印的是申请书号 SBZ20250900116，
# 与站点用的任务书号不同是刻意的，不要因此把 bib 改回 SBZ，也不要当成数据错误。
GRANT_ALIAS = {
    'SBZ20250900116': 'BZ2025029',
}

aff_dict={}
aff_dict['Yi-Yang'] = 'Professor @ ZJU'
aff_dict['Tat-Seng-Chua'] = 'Professor @ NUS'
aff_dict['Linchao-Zhu'] = 'AP @ ZJU'
aff_dict['Liang-Zheng'] = 'Professor @ ANU'  # 2026-11 核：ORCID 记载 2026-06 由 Associate Professor 升 Professor。
                                             # ORCID 另有一条 2026-10 起 University of Sydney (Professor)，但本人主页、
                                             # Google Scholar、OpenAlex 仍都是 ANU，四对一 → 先按 ANU 写，待本人确认再改。
aff_dict['Zhun-Zhong'] = 'AP @ the University of Trento'
aff_dict['Zhiding-Yu'] = 'Senior Scientist @ Nvidia'
aff_dict['Yutian-Lin'] = 'AP @ Wuhan University'
aff_dict['Yunchao-Wei'] = 'Professor @ Beijing Jiaotong University'
aff_dict['Tingyu-Wang'] = 'AP @ Hangzhou Dianzi University'
aff_dict['Xuanmeng-Zhang'] = 'PhD Student @ UTS'
aff_dict['Leigang-Qu'] = 'PhD Student @ NUS'
aff_dict['Mu-Chen'] = 'Postdoc @ MBZUAI'  # 2026-11 核：本人主页与 ORCID 一致 —— 2026-02 起 MBZUAI 博后，
                                          # UTS 博士 2022–2025 已毕业。
aff_dict['Xu-Zhang'] = 'PhD Student @ ZJU'
aff_dict['Yifan-Sun'] = '@ Baidu Research'
aff_dict['Errui-Ding'] = '@ Baidu Research'


html_filename_total = []
all_pub,all_ccf,all_acmieee, all_conf, all_trans = 0,0,0,0,0

for pubsource in publist:    
    parser = bibtex.Parser()
    bibdata = parser.parse_file(publist[pubsource]["file"])

    #loop through the individual references in a given bibtex file
    for bib_id in bibdata.entries:
        #reset default date
        pub_year = "1900"
        pub_month = "01"
        pub_day = "01"
        
        b = bibdata.entries[bib_id].fields
        
        try:
            pub_year = f'{b["year"]}'

            #todo: this hack for month and day needs some cleanup
            if "month" in b.keys(): 
                if(len(b["month"])<3):
                    pub_month = "0"+b["month"]
                    pub_month = pub_month[-2:]
                elif(b["month"] not in range(12)):
                    tmnth = strptime(b["month"][:3],'%b').tm_mon   
                    pub_month = "{:02d}".format(tmnth) 
                else:
                    pub_month = str(b["month"])
            if "day" in b.keys(): 
                pub_day = str(b["day"])

                
            pub_date = pub_year+"-"+pub_month+"-"+pub_day
            
            #strip out {} as needed (some bibtex entries that maintain formatting)
            clean_title = b["title"].replace("{", "").replace("}","").replace("\\","").replace(" ","-")    

            url_slug = re.sub("\\[.*\\]|[^a-zA-Z0-9_-]", "", clean_title)
            url_slug = url_slug.replace("--","-")

            md_filename = (str(pub_date) + "-" + url_slug + ".md").replace("--","-")
            #html_filename = (str(pub_date) + "-" + url_slug).replace("--","-")
            html_filename = url_slug[0:8] + pub_year
            if html_filename in html_filename_total:
                html_filename += '_1'
            html_filename_total.append(html_filename)
            #Build Citation from text
            citation = ""
            allauthor = ""
            doi = ""
            oral = ""
            arxiv = ""
            single_authors = []
            if "doi" in b.keys():
                doi = b["doi"]
            if "note" in b.keys():
                oral = b["note"]
            # arXiv 编号：优先取 bib 的 eprint 字段。它既可能是裸编号（2003.03773），
            # 也可能被写成 "arXiv:2003.03773" 或整条 abs 链接，这里统一归一化成裸编号，
            # 供 single.html 生成 citation_arxiv_id 与 JSON-LD sameAs。
            if "eprint" in b.keys() and str(b["eprint"]).strip():
                arxiv = str(b["eprint"]).strip()
                arxiv = arxiv.rsplit("arxiv.org/abs/", 1)[-1].split("arXiv:")[-1].strip()
                arxiv = arxiv.split()[0] if arxiv.split() else ""
                arxiv = re.sub(r"v\d+$", "", arxiv)
            
            # KeyBERT 必须吃「正常标题」：clean_title 已把空格换成连字符，分词器会把词切断
            # （'re-identification' 被切成 're'+'identification'），产出 'boxes unsupervised 3d' 这类残片。
            raw_title = b["title"].replace("{", "").replace("}", "").replace("\\", "")
            lower_title = raw_title.lower()
            # 下面的硬编码规则沿用原有的连字符形式匹配，保持行为完全不变
            match_title = clean_title.lower()
            keywords=" " + extract_keywords_bert(lower_title)
            # 下面这段是「稳定 tag」的唯一来源：按标题里的关键词命中整套固定词表，
            # 产出的 slug（object-re-identification / content-based-retrieval / person-re-id /
            # person-retrieval / person-search / domain-adaptation / visual-geo-localization /
            # spatial-intelligence / uncertainty-learning / uncertainty-estimation / aigc）
            # 被 _includes/pyramid.html 的节点链接直接引用，改词会断链。
            # KeyBERT 那部分（keywords 初值）只用于页面上的关键词云，产出的是 1–2 篇规模的
            # 长尾 tag，不要拿它当导航目标。改完请跑文件末尾的 PINNED_TAGS 自检。
            if "re-identification" in match_title or "reidentification" in match_title or "retrieval" in match_title:
                keywords += "object re-identification, " 
                keywords += "content-based retrieval, "
                
            if "person" in match_title or "pedestrian" in match_title or "human" in match_title:
                keywords += "person re-id, "
                keywords += "person retrieval, "
                keywords += "person search, "
                
            if "adaptation" in match_title or "domain" in match_title:
                keywords += "domain adaptation, "
                
            if "geo-localization" in match_title:
                keywords += "visual geo-localization, " 
                keywords += "spatial intelligence, "
            
            if "uncertainty" in match_title:
                keywords += "uncertainty learning, " 
                # 「uncertainty estimation」是本人研究主线对外用的说法（IJCV'21 那篇的标题词），
                # _includes/pyramid.html 的 L1 节点直接链到 /tag/uncertainty-estimation，
                # 所以这里必须一并产出；只保留 uncertainty learning 会让节点链接 404。
                keywords += "uncertainty estimation, "
            
            if "generation" in match_title or "reconstruction" in match_title or "generated" in match_title or "synthesized" in match_title:
                keywords += "aigc, "
            
            keywords = keywords[:-2]
            tags = keywords.split(',')
            for tag in tags:
                if tag == ' ': continue
                if tag[0] == ' ': tag = tag[1:]
                tagname = tag.replace(' ','-')
                if not os.path.isfile("../_tag/" + tagname + ".md"):
                    with open("../_tag/" + tagname + ".md", 'w') as f:
                        f.write("---\ntitle: \""   + tag.title()  + '"\n')
                        f.write("""layout: archive""")
                        f.write("""\ncollection: tag""")
                        f.write("""\npermalink: /tag/""" +tagname)
                        f.write("""\nauthor_profile: false""")
                        f.write("\n---\n\n")
                        f.write('{{% assign pubs_tag = site.publications | where_exp:"item", "item.keywords contains \'{}\'" | sort: "venue" %}}\n'
                        '{{% for post in pubs_tag %}}\n'
                        '  {{% include archive-single.html %}}\n'
                        '{{% endfor %}}'.format(tag))

            # --- Funding ---
            # b["funding"] 形如: "NSFC-62306297, FDCT-0154/2022/A3"
            funding_field = b.get("funding", "").strip()   # 用 .get 兜底，没写 funding 的论文不报错
            funding_list = []                               # 收集本文的基金号，稍后写进 publication front matter

            if funding_field:
                for grant in funding_field.split(','):
                    grant = grant.strip()
                    if not grant:
                        continue
                    grant = GRANT_ALIAS.get(grant, grant)   # 同项目多编号 → 任务书编号
                    if grant not in funding_list:
                        funding_list.append(grant)
            # 基金号可能带 '/' 或空格(如 FDCT-0154/2022/A3)，做 slug 供文件名/permalink 用
                    grant_slug = grant.replace('/', '-').replace(' ', '-')
                    fpath = "../_funding/" + grant_slug + ".md"

                    if not os.path.isfile(fpath):           # 去重：多篇论文共用同一基金，只建一次页
                        with open(fpath, 'w') as f:
                            f.write("---\n")
                            f.write('title: "' + grant + '"\n')
                            f.write("layout: archive\n")
                            f.write("collection: funding\n")
                            f.write("permalink: /funding/" + grant_slug + "\n")
                            f.write("author_profile: false\n")
                            f.write("---\n\n")
                            f.write(
                                '{% assign pubs_fund = site.publications | where_exp:"item", '
                                '"item.funding contains \'' + grant + '\'" | sort: "date" | reverse %}\n'
                                '{% for post in pubs_fund %}\n'
                                '  {% include archive-single.html %}\n'
                                '{% endfor %}'
                    )

            # 别名归一 + 去重后的基金串写回 publication 的 funding 字段
            funding_field = ", ".join(funding_list)

            for author in bibdata.entries[bib_id].persons["author"]:
                #print(author)
                author.last_names[0] = author.last_names[0].replace('*','')
                citation = citation+" "+author.first_names[0]+" "+author.last_names[0]+", "
                #allauthor = allauthor +" "+author.first_names[0]+" "+author.last_names[0]+", "
                coname = author.first_names[0]+"-"+author.last_names[0]
                coname = coname.lower()
                canon_first, canon_last = AUTHOR_ALIAS.get(
                    (author.first_names[0], author.last_names[0]),
                    (author.first_names[0], author.last_names[0]))
                canon_slug = canon_first+"-"+canon_last
                canon_coname = canon_slug.lower()
                if author.first_names[0]=="Zhedong":
                    allauthor = allauthor+"<strong><a href=\"https://zdzheng.xyz/authors/"+ canon_slug+"\" class=\"author\">" + author.first_names[0]+" "+author.last_names[0] + "</a></strong>" +", "
                elif canon_coname in coauthor_dict: # add icon
                    allauthor = allauthor + "<a href=\"https://zdzheng.xyz/authors/"+ canon_slug+"\" class=\"author\"> <img src= \"" + coauthor_dict[canon_coname] + "\" alt=\"%s\""%coname + " style=\"border-radius: 50%; height:20px; width:20px\">" + author.first_names[0]+" "+author.last_names[0] + "</a>" +", "
                else:
                    allauthor = allauthor+"<a href=\"https://zdzheng.xyz/authors/"+ canon_slug+"\" class=\"author\">" + author.first_names[0]+" "+author.last_names[0] + "</a>" +", "
                authors_filename = canon_slug+".md"
                single_authors.append(authors_filename)
                if not os.path.isfile("../_authors/" + authors_filename):
                    with open("../_authors/" + authors_filename, 'w') as f:
                        single_author = "---\ntitle: \""   + canon_first+" "+canon_last  + '"\n'
                        f.write(single_author)
                        f.write("""collection: authors""")
                        f.write("""\npermalink: /authors/""" +canon_slug)
                        f.write("""\nauthor_profile: false""")
                        if canon_coname in coauthor_dict:
                            f.write("""\nimg: """ + coauthor_dict[canon_coname])
                        f.write("\n---") 
                        if canon_coname in aff_dict:
                            f.write("""\n<i>""" + aff_dict[canon_coname]+ """</i>""")
                        #    f.write("\n <img " + "src='"+coauthor_dict[coname] + "', alt='" + coname + "', width=30%"+ ">")                       
            allauthor =  allauthor[0:-2]
            #allauthor = allauthor.replace("Zhedong Zheng","<strong>Zhedong Zheng</strong>")
            #citation title
            citation = citation + "\"" + html_escape(b["title"].replace("{", "").replace("}","").replace("\\","")) + ".\""

            #add venue logic depending on citation type
            venue = publist[pubsource]["venue-pretext"]+b[publist[pubsource]["venuekey"]].replace("{", "").replace("}","").replace("\\","")

            citation = citation + " " + html_escape(venue)
            citation = citation + ", " + pub_year + "."
            
            for single_author in single_authors:
                with open("../_authors/" + single_author, 'a') as f:
                    f.write("\n <li>" + html_escape(citation) + "<a href='https://zdzheng.xyz/publication/"+html_filename + "'>[Link]</a> </li>")

            ## YAML variables
            md = "---\ntitle: \""   + html_escape(b["title"].replace("{", "").replace("}","").replace("\\","")) + '"\n'
            
            md += """collection: """ +  publist[pubsource]["collection"]["name"]

            _permalink = publist[pubsource]["collection"]["permalink"] + html_filename
            md += """\npermalink: """ + _permalink
            if _permalink in _prev_og_image:
                md += "\nog_image: '" + _prev_og_image[_permalink] + "'"
            
            note = False
            if "note" in b.keys():
                if len(str(b["note"])) > 5:
                    md += "\nexcerpt: '" + html_escape(b["note"]) + "'"
                    note = True

            md += "\ndate: " + str(pub_date) 

            md += "\ndoi: " + doi

            if arxiv:
                md += "\narxiv: '" + arxiv + "'"
            
            md += "\noral: " + oral

            md += "\nkeywords: " + keywords
            
            md += "\nfunding: " + funding_field
             
            # "ACM International Conference on Multimedia (ACM MM) - BNI Track" 这类非 regular track 的写法，
            # 把 track 拆成独立字段，venue 只留会议名，避免污染 citation_conference_title / JSON-LD isPartOf
            venue_norm = normalize_venue(html_escape(venue))
            track = ""
            if " - " in venue_norm:
                head, tail = venue_norm.rsplit(" - ", 1)
                if tail.strip().endswith("Track"):
                    venue_norm, track = head.strip(), tail.strip()

            md += "\nvenue: '" + venue_norm + "'"

            if track:
                md += "\ntrack: '" + track + "'"

            pub, ccf, acmieee, conf, trans = check_venue(venue_norm)
            all_pub +=pub
            all_ccf +=ccf
            all_conf += conf
            all_trans += trans
            all_acmieee +=acmieee
            url = False
            if "url" in b.keys():
                if len(str(b["url"])) > 5:
                    md += "\npaperurl: '" + b["url"] + "'"
                    url = True
            
            blog = False        
            if "blog" in b.keys():
                if len(str(b["blog"])) > 5:
                    md += "\nblog: '" + b["blog"] + "'"
                    blog = True

            video = False
            if "video" in b.keys():
                if len(str(b["video"])) > 5:
                    md += "\nvideo: '" + b["video"] + "'"
                    video = True

            code = False
            if "code" in b.keys():
                if len(str(b["code"])) > 5:
                    md += "\ncode: '" + b["code"] + "'"
                    code = True

            md += "\nauthor: '" + allauthor + "'"
            md += "\nsqlauthor: '" +  '{"@type": "Person","name": "' + '{"@type": "Person","name": "'.join(name.replace('.md','"}, ').replace('-',' ') for name in single_authors) 
            md = md[0:-2]+ "'" # remove the final dot
            if "doi" in b.keys():
                md += "\ncitation: '" + html_escape(citation) + ' DOI: ' + str(doi) +"'"
            else:
                md += "\ncitation: '" + html_escape(citation) + "'"

            # 摘要走纯文本清洗（页面可见 + meta description + JSON-LD 都用这个字段）；
            # bib: 块（下面 bibx）保持原始 BibTeX 不动，那份是给人复制进 .tex 的
            if "abs" in b.keys(): 
                md += "\nabs: '" + to_plain_text(b["abs"]).replace("'", "''")  + "'"
            if "abstract" in b.keys():
                md += "\nabs: '" + to_plain_text(b["abstract"]).replace("'", "''")  + "'"

            _lmd = get_git_date("../_publications/" + os.path.basename(md_filename))
            if _lmd:
                md += "\nlast_modified_at: " + _lmd
            md +="\npub_year: '" + html_escape(pub_year)+"'"

            bibx = "\nbib: >\n    " + bibdata.entries[bib_id].to_string('bibtex')[:-3] + "\n    }\n"
            md += bibx.replace(',\n', ',<br>').replace('<br>    ','<br>')
            md += "\n---"

            
            ## Markdown description for individual page
            #if note:
            #    md += "\n" + html_escape(b["note"]) + "\n"

            #if url:
            #    md += "\n[Access paper here](" + b["url"] + "){:target=\"_blank\"}\n" 
            #else:
            #    md += "\nUse [Google Scholar](https://scholar.google.com/scholar?q="+html.escape(clean_title.replace("-","+"))+"){:target=\"_blank\"} for full citation"

            md_filename = os.path.basename(md_filename)
            
            with open("../_publications/" + md_filename, 'w') as f:
                f.write(md)

            print(f'SUCESSFULLY PARSED {bib_id}: \"', b["title"][:60],"..."*(len(b['title'])>60),"\"")
        # field may not exist for a reference
        except KeyError as e:
            print(f'WARNING Missing Expected Field {e} from entry {bib_id}: \"', b["title"][:30],"..."*(len(b['title'])>30),"\"")
            continue

# --- og_image：旧图写回后，仍缺的（新论文）交给 make_teasers.py 补 ---------------
# 上面按 permalink 把历史 og_image 写回了；剩下的只可能是本次新增、还没有分享图
# 的论文。只对「有本地 PDF（/files/... 且文件存在）」的调用 scripts/make_teasers.py
# 渲染补齐（脚本本身是幂等的：PDF 没变、图已存在就跳过）。渲染依赖 PyMuPDF 或
# macOS sips，失败不阻断 bib→md 构建，只告警。
def _needs_og_image(md_path):
    text = open(md_path, encoding='utf-8').read()
    if re.search(r'^og_image:', text, re.M):
        return False
    m = re.search(r'^paperurl:\s*(.+)$', text, re.M)
    if not m:
        return False
    u = m.group(1).strip().strip("'\"")
    i = u.find('/files/')
    return i >= 0 and os.path.isfile(os.path.join(_ROOT, u[i + 1:]))


_missing_og = [n for n in sorted(os.listdir('../_publications'))
               if n.endswith('.md') and _needs_og_image(os.path.join('../_publications', n))]
if _missing_og:
    print('🖼  新论文缺 og_image %d 篇，调用 scripts/make_teasers.py 生成…' % len(_missing_og))
    _r = subprocess.run([sys.executable, os.path.join(_ROOT, 'scripts', 'make_teasers.py')],
                        capture_output=True, text=True)
    _out = (_r.stdout or '') + (_r.stderr or '')
    for _line in _out.strip().splitlines():
        print('   ' + _line)
    if _r.returncode != 0:
        print('⚠️  make_teasers.py 退出码 %s，下列论文将没有 og_image: %s'
              % (_r.returncode, ', '.join(_missing_og)))
    else:
        _still = [n for n in _missing_og
                  if not re.search(r'^og_image:', open(os.path.join('../_publications', n), encoding='utf-8').read(), re.M)]
        if _still:
            print('⚠️  仍缺 og_image（无渲染器或渲染失败）:',
                  ', '.join(n[:50] for n in _still))
else:
    print('🖼  og_image 无缺失（沿用/写回 %d 篇，无新增需要生成）' % len(_prev_og_image))

# --- 固定 tag 自检 ---
# _includes/pyramid.html 的研究金字塔直接写死了下面这些 /tag/<slug>，只由上面那几条
# 标题规则产出（KeyBERT 的长尾关键词不算）。规则改名、删条件，或者某类论文暂时清空时，
# 页面链接会静默 404，构建本身不会报错。所以重建完在这里核一遍，缺了就打印醒目告警。
PINNED_TAGS = (
    'aigc',                       # generation / reconstruction / generated / synthesized
    'uncertainty-estimation',     # uncertainty
    'spatial-intelligence',       # geo-localization
    'object-re-identification',   # re-identification / reidentification / retrieval
    'domain-adaptation',          # adaptation / domain
)
_missing = [t for t in PINNED_TAGS if not os.path.isfile('../_tag/' + t + '.md')]
if _missing:
    print('⚠️  pyramid.html 引用的 tag 缺失:', ', '.join(_missing), '—— 节点链接会 404')
else:
    print('✅ pyramid.html 的 %d 个 tag 链接全部存在' % len(PINNED_TAGS))

def insert_after_frontmatter(filepath, old_pattern, insert_text):
    """智能更新：若统计句已存在则替换，否则在 front matter 后插入"""
    insert_text = insert_text.strip()
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()


    if re.search(old_pattern, content):
        # ✅ 已存在 -> 仅替换这一句，不影响其他内容
        new_content = re.sub(old_pattern, insert_text, content, count=1)
        print("🔄 已替换现有统计信息")
    else:
        # ➕ 不存在 -> 在 YAML front matter 结束后插入
        fm_pattern = r'^(\s*---\s*\n.*?\n\s*---\s*\n)'
        match = re.match(fm_pattern, content, re.DOTALL)
        if not match:
            raise ValueError("❌ 未找到标准的 YAML front matter (--- ... ---)")
        new_content = content[:match.end()] + insert_text + content[match.end():]
        print("➕ 首次插入统计信息")

    # 2. 写回文件
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f"✅ 更新完成: {filepath}")

            
print("pubs: %d"%all_pub, "ccfA: %d"%all_ccf, "acm-ieee:%d"%all_acmieee, "conf:%d"%all_conf, "trans:%d"%all_trans)
old_pattern = r'I have published \d+ papers, including \d+ ccf-A and \d+ IEEE/ACM journals\.'
insert_text = "I have published %d papers, including %d ccf-A and %d IEEE/ACM journals. "%(all_pub, all_ccf, all_acmieee)
insert_after_frontmatter("../_pages/publications.md", old_pattern, insert_text)

old_pattern = r'He has published \d+ papers in top-tier international conferences and journals, including CVPR, ICCV, TPAMI, IJCV, and ACM MM\. Among these, \d+ are CCF-A papers, \d+ are IEEE/ACM Transactions, and 9 are ESI highly cited papers\.'
insert_text = "He has published %d papers in top-tier international conferences and journals, including CVPR, ICCV, TPAMI, IJCV, and ACM MM. Among these, %d are CCF-A papers, %d are IEEE/ACM Transactions, and 9 are ESI highly cited papers."%(all_pub, all_ccf, all_acmieee)
insert_after_frontmatter("../_pages/recruitment_en.md", old_pattern, insert_text)

old_pattern = r'发表了\d+篇论文，其中\d+篇为CCF-A类论文，\d+篇发表于IEEE/ACM Transactions'
insert_text = "发表了%d篇论文，其中%d篇为CCF-A类论文，%d篇发表于IEEE/ACM Transactions"%(all_pub, all_ccf, all_acmieee)
insert_after_frontmatter("../_pages/recruitment.md", old_pattern, insert_text)



