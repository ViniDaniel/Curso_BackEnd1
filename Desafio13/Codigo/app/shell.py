from app.models import Equipe, Integrante

alpha = Equipe(nome="Alpha")
alpha.save()

beta = Equipe(nome="Beta")
beta.save()

Integrante.objects.create(Equipe=alpha, email="fulano@email.com", nome_completo="Fulano de Tal")
Integrante.objects.create(Equipe=alpha, email="sicrano@email.com", nome_completo="Sicrano da Silva")
Integrante.objects.create(Equipe=beta, email="beltrano@email.com", nome_completo="Beltrano de Sá")