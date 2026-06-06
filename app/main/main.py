from app.utils import img_feature

def main():
    proportions_malade = img_feature.proportion_rouille_type("images/malade")
    print("Pour les feuilles malades :")
    print("Proportions de rouille :", [f"{x:.2f}" for x in proportions_malade])

    proportions_saine = img_feature.proportion_rouille_type("images/saine")
    print("Pour les feuilles saines :")
    print("Proportions de rouille :", [f"{x:.2f}" for x in proportions_saine])


if __name__ == "__main__":
    main()