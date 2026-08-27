def compare_loglan(df):
    # Check for changes in assignment between 1975 and 1989

    df = df.fillna('')
    df1 = df.loc[df["1975 L4/5"] != "-----", ["1975 L4/5", "word", "meaning notes"]]
    df2 = df.loc[df["1989 Loglan 1"] != "-----", ["1989 Loglan 1", "word", "meaning notes"]]

    df_comp = df1.merge(df2, left_on="1975 L4/5", right_on="1989 Loglan 1", how="inner")
    df_comp = df_comp[
        (df_comp["word_x"] != df_comp["word_y"])
         & (df_comp["meaning notes_x"] != df_comp["meaning notes_y"])
        ]

    df_comp2 = df.loc[:, ["word", "meaning notes", "1975 L4/5", "1989 Loglan 1"]]
    df_comp2a = df_comp2[(df_comp2["1975 L4/5"] != "-----") & (df_comp2["1989 Loglan 1"].isin(("*-----", "*?????")))] # only occuring 1975
    df_comp2b = df_comp2[(df_comp2["1975 L4/5"] == "-----") & (df_comp2["1989 Loglan 1"] != "-----")] # only occuring 1975

    print(df_comp)  # renro/cecla, punfo > curve/manfo
    # print(df_comp2a)
    print(df_comp2a["1975 L4/5"].to_list())

    # Loglan words deleted between 1975 and 1989
    ['karto', 'konva', 'londa', 'marme', 

     'senta', 'gonju', 'loksi', 'nerne', 'megru', 'nenlo', 
     'plano', 'sagla', 'cormi', 'galru', 'konse']

    # print(df_comp2b)
    print(df_comp2b["1989 Loglan 1"].to_list())

    # Loglan words added between 1975 and 1989    

    ## without Lojban counterparts. imo fu'ivla suffice for most of these 
    ['*bordo', '*brihe', '*bucto', '*cabli', '*catra', '*cimpe', 
     '*dalra', '*farsa/i/o', '*glopa', '*gorla', '*gumbo', '*lansa', 
     '*larka', '*manga', '*mirdo', '*negvo', '*norga/i/o', '*nukle', ''
     '*panhi', '*parka', '*patmi', '*perla', '*polka/i/o', '*porto', 
     '*pozvo', '*sakhi', '*satni', '*suske', '*svera/i/o', '*troti', '*volta', ]

    ## with Lojban counterparts
    ['*bloku', '*konce', '*intestini', '*munce', '*pansu', 
     '*ramgu', '*decti', '*galno', '*dekto', '*cikli', '*herzi', '*frelo', 
     '*fighe', '*frika/i/o', '*gigdo', '*gramo', '*polji', '*melhone', 
     '*genhe', '*bakteri', '*speci', '*kilto', '*kleni', '*kolhe', 
     '*krisitali', '*kultu', '*lupsu', '*proteini', '*mamla', '*rapcu', 
     '*magne', '*tciro', '*megdo', '*mikti', '*milti', '*metro', '*nanti', 
     '*tciha', '*ketli', '*pikti', '*polsi', '*penre', '*celhu', '*kredi', 
     '*sadna', '*kadta', '*maksi', '*minmi', '*sibli', '*snalo', '*gesko', '*hekto', '*helna/i/o', '*purpu']
    
    return df_comp