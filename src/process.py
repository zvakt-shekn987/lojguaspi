import pandas as pd
import numpy as np

import data as dat
from src.process_sub1 import compare_loglan

def get_thematic():
    df = pd.read_csv("data/lojban-thesaurus.md", sep='⚘', skiprows=4, keep_default_na=False, na_values=[""])
    df.columns = ["word",]

    parts = df["word"].str.partition(sep='`](', expand=True)
    df["word"], df["gloss"] = parts[0], parts[2]

    parts  = df["gloss"].str.partition(sep='")** (', expand=True)
    df["gloss"] = parts[2]
    df["word"] = df["word"].str.lstrip("* **[`")
    df["gloss"] = df["gloss"].str.rstrip(")")

    parts  = df["gloss"].str.partition(sep=' ‘', expand=True)
    df["gloss"], df["mnemonic_en"] = parts[0], parts[2]
    df["mnemonic_en"] = df["mnemonic_en"].str.rstrip("’")

    for i in range(1, 4):

        semgroup = f"semgroup{i}"
        hashtag = f"{'#' * i} "

        semgroup_id = f"semgroup{i}_id"
        semgroup_id_prev = f"semgroup{i-1}_id"

        mask = df["word"].str.startswith(hashtag)
        df.loc[mask, semgroup] = df.loc[mask, "word"]
        df.loc[mask, "word"] = ''
        df[semgroup] = df[semgroup].str.lstrip(hashtag)

        parts  = df[semgroup].str.partition(sep=' ', expand=True)
        df[semgroup_id], df[semgroup] = parts[0], parts[2]

        df[semgroup] = df[semgroup].ffill()
        df[semgroup_id] = df[semgroup_id].ffill()

        if i > 1:
            # Checks if semgroup and parent semgroup match
            parts = df[semgroup_id].str.rpartition(sep='.', expand=True) 
            ser_validate = parts[0]
            mask = df[semgroup_id_prev] == ser_validate
            df.loc[~mask, semgroup] = np.nan
            df.loc[~mask, semgroup_id] = np.nan

    df = df.replace('', np.nan)
    df = df[df["word"].notna()]
    df = df.reset_index().rename(columns={"index":"id_thematic"})

    return df

def get_loglan1():
    df = pd.read_csv("data/oldlog.txt", skiprows=140, sep='\t', keep_default_na=False, na_values=[""])
    df.columns = ['word', '1975 L4/5', '1975 expansion', '1989 Loglan 1', '1989expansion', 'better Lojban']

    parts = df["better Lojban"].str.partition(sep='(', expand=True)
    df["better Lojban"], df["meaning notes"] = parts[0], parts[2]

    df["word"], df["Lojban_sense"] = df["word"].str[:5], df["word"].str[5:]

    for col in df.columns:
        df[col] = df[col].str.strip()

    df["meaning notes"] = df["meaning notes"].str.strip(')')

    return df

def get_lensisku():
    df = pd.read_csv("data/dictionary-en.tsv", sep='\t', keep_default_na=False, na_values=[""])
    df = df[df["type"].isin(["gismu"])] # , "experimental gismu", "cmavo", "experimental cmavo"
    return df

def get_json(scri):
    df = pd.read_json(f"data/{scri}.json", typ='series').reset_index()
    df.columns = ["word", scri]
    return df    

def get_etym(lang):
    etym_cols = dat.etym_cols[lang]
    df = pd.read_csv(f"data/lojban-etymology/{lang}/lojban-source-words_{lang}.txt", sep='\t', keep_default_na=False, na_values=[""]) 
    df.columns = etym_cols
    df = df.rename(columns={"lojb": "word"})
    return df

def get_xankua():
    df = pd.read_csv("data/xankua.tsv", sep='\t', keep_default_na=False, na_values=[""])

    df["Loglan"] = df["Loglan"].fillna('')
    mask = df["Loglan"].str.endswith('*')
    df.loc[mask, "Loglan_n"] = '*'
    df.loc[mask, "Loglan"] = df.loc[mask, "Loglan"].str[:-1]

    return df

def match_by_gloss(df):
    """Resorted to where Loglan entries not matched."""

    df_gl_guaspi = df[["Word", "Engl"]]
    df_gl_guaspi["Engl"] = df_gl_guaspi["Engl"].str.split(',')
    df_gl_guaspi = df_gl_guaspi.explode("Engl")
    df_gl_guaspi = df_gl_guaspi[
        df_gl_guaspi["Word"].notna()
        & df_gl_guaspi["Engl"].notna()
    ]

    df_gl_guaspi = df_gl_guaspi.groupby('Engl')['Word'].apply(list).reset_index()
    df_gl_guaspi["Word"] = df_gl_guaspi["Word"].str.join('·')

    # print(df_gl_guaspi[df_gl_guaspi.duplicated("Engl")].sort_values("Engl"))
    # exit()


    mask = df[df["Lojban"] == ""]





def main():

    df = get_xankua()
    df = df.reset_index(names="id_xk")

    # compare_loglan(get_loglan1())
    # exit()

    df_logl = get_loglan1()[["word", "Lojban_sense", "1975 L4/5", "1989 Loglan 1"]]
    mask = df_logl["1989 Loglan 1"] == "-----"
    df_logl.loc[mask, "1989 Loglan 1"] = df_logl.loc[mask, "1975 L4/5"]
    df_logl = df_logl.drop(columns="1975 L4/5").rename(columns={"word" : "Lojban", "1989 Loglan 1" : "Loglan"})
    # df_logl = df_logl[df_logl["Lojban"] != "-----"]

    df_lsku = get_lensisku()[["word", "glossword_1"]].rename(columns={"word" : "Lojban"})

    df = df.merge(df_logl, on="Loglan", how="outer")
    df = df.merge(df_lsku, on="Lojban", how="outer")

    match_by_gloss(df)

    # print(df.loc[df["Lojban"].notna(), ["Word", "Lojban", "Lojban_sense"]])

    # print(df.columns)
    ['Word', 'Class', 'Rank', 'Thes', 'Engl', 'Phon', 'Chinese', 'Latin',
       'Loglan', 'Xref', 'Definition', 'Comments', 'Lojban', 'Lojban_sense',
       'glossword_1']

    df = df.sort_values("id_xk")

    (df[['Class', 'Rank', 'Thes', 'Xref', 'Word', 'Loglan', 'Loglan_n', 'Lojban', 'Lojban_sense', 'glossword_1', 'Engl']]
     .to_csv("data/output/lojguaspi.tsv", sep='\t', encoding="utf-8"))

    return df
