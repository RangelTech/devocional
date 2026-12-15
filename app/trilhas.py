"""Trilhas do ano por tema e páginas por tradição cristã (spec 107 §2). Entram nas páginas pessoais, antes do miolo de 365 dias.

Cada mês: (título, referência, reflexão, prática, pergunta, oração). A oração termina com o fechamento da tradição da pessoa.
"""
from __future__ import annotations

TEMAS = {
    "individual": {"nome": "Minha vida com Deus", "sub": "12 meses para a sua fé crescer no dia a dia", "meses": [
        ("Recomeçar com Deus", "Lamentações 3:22-23",
         "Janeiro não apaga o ano que passou, mas Deus oferece algo melhor que um calendário novo: misericórdia nova a cada manhã. "
         "Recomeçar com Ele não é prometer perfeição; é voltar a cada dia para o lugar onde a graça está. A fidelidade dele não "
         "depende da sua constância, e é justamente isso que dá coragem para tentar de novo.",
         "Escolha um horário fixo para os seus cinco minutos e coloque um alarme com o nome “Encontro com Deus”.",
         "O que eu preciso deixar em 2026 para caminhar mais leve?",
         "Senhor, obrigado porque o teu amor não acabou. Recebo hoje a tua misericórdia nova e começo este ano de mãos dadas contigo."),
        ("Ouvir antes de falar", "1 Samuel 3:10",
         "Samuel era menino quando aprendeu a frase que muita gente adulta esquece: “Fala, Senhor, que o teu servo ouve”. Oração "
         "não é só pedir; é também fazer silêncio para Deus falar pela Palavra, pela consciência e pelas pessoas. Quem só fala, "
         "cansa; quem aprende a ouvir, descansa.",
         "Na oração deste mês, fique um minuto em silêncio antes de pedir qualquer coisa. Anote o que vier ao coração.",
         "Em que área da minha vida eu tenho falado muito e ouvido pouco?",
         "Fala, Senhor, que eu quero ouvir. Acalma o barulho de dentro de mim e me ensina a reconhecer a tua voz."),
        ("Oração no secreto", "Mateus 6:6",
         "Jesus ensina a fechar a porta do quarto. Não porque a oração seja escondida, mas porque o lugar secreto é onde a "
         "gente para de representar. Ali não há plateia, só um Pai que vê e recompensa. A vida de fé pública nasce de uma vida "
         "de fé particular.",
         "Defina o seu “quarto”: um cantinho da casa, o carro antes de sair, a varanda. Use sempre o mesmo lugar.",
         "Como seria a minha oração se ninguém nunca soubesse que eu oro?",
         "Pai, eu entro no meu quarto e fecho a porta. Aqui sou só eu e Tu. Recebe a minha oração sincera, do jeito que ela é."),
        ("A cruz e o perdão", "Lucas 23:34",
         "Pregado na cruz, Jesus ora por quem o crucificava. O perdão dele não esperou o arrependimento dos outros. Perdoar não é "
         "dizer que não doeu nem voltar a confiar em quem machuca; é entregar a Deus a cobrança da dívida. Quem perdoa sai da "
         "prisão primeiro.",
         "Escreva o nome de uma pessoa que você precisa perdoar e ore por ela uma vez por dia, durante este mês.",
         "Que mágoa eu ainda alimento e que já está me custando caro?",
         "Jesus, Tu perdoaste na cruz. Eu não consigo sozinho, mas decido entregar a Ti esta dívida. Cura o que ficou ferido."),
        ("Coração grato", "1 Tessalonicenses 5:16-18",
         "Dar graças em tudo não é agradecer pelo que é ruim; é reconhecer que, mesmo no ruim, Deus continua bom e presente. A "
         "gratidão treina o olhar: quem agradece passa a enxergar o que antes passava despercebido. E um coração que enxerga "
         "o cuidado de Deus fica menos ansioso.",
         "Antes de dormir, anote três coisas pelas quais você agradece hoje. Sem repetir nenhuma durante o mês.",
         "Qual bênção eu recebo todo dia e nunca agradeci?",
         "Obrigado, Senhor, pelo pão, pelo ar, pelas pessoas e pela tua presença. Ensina o meu coração a perceber o teu cuidado."),
        ("Descanso para a alma", "Mateus 11:28-30",
         "Jesus não chama os fortes; chama os cansados. O jugo dele é suave porque Ele carrega junto. Muitas vezes o cansaço não "
         "vem do trabalho, mas de tentar controlar o que não está nas nossas mãos. Descansar é confiar o resto a Deus.",
         "Separe um dia por semana com um tempo sem tela e sem tarefa, só para estar com a família e com Deus.",
         "Que peso eu carrego que nunca foi meu para carregar?",
         "Jesus, eu venho cansado. Tiro dos meus ombros o que não é meu e recebo o teu descanso."),
        ("Vigiar e resistir", "1 Coríntios 10:13",
         "Toda tentação parece única, mas a Palavra diz que é comum, e que Deus sempre deixa uma saída. Vigiar é conhecer os "
         "próprios pontos fracos e não brincar perto deles. A saída quase sempre aparece antes da queda, não depois.",
         "Identifique a hora e o lugar em que você mais cai. Mude uma coisa concreta nesse cenário.",
         "Qual é a porta que eu deixo aberta e depois culpo a tentação?",
         "Senhor, Tu conheces as minhas fraquezas. Mostra a saída a tempo e me dá coragem para usá-la."),
        ("Quem eu sou em Cristo", "Efésios 2:10",
         "Você não é o que os outros disseram, nem o seu pior erro. A Palavra chama você de obra de Deus, feita com propósito, "
         "com boas obras preparadas de antemão. Identidade firme não vem de desempenho; vem de pertencer.",
         "Escreva num papel: “Sou obra de Deus, criado para o bem” e deixe no espelho do banheiro.",
         "Que mentira sobre mim mesmo eu ainda acredito?",
         "Pai, eu sou teu. Arranca de mim as vozes que me diminuem e firma a minha identidade no teu amor."),
        ("A Palavra que guia", "Salmos 119:105",
         "Uma lâmpada para os pés não ilumina a estrada inteira; ilumina o próximo passo. Assim é a Palavra: raramente mostra "
         "o plano completo, mas sempre mostra o passo de hoje. Quem lê pouco a pouco, todos os dias, anda menos no escuro.",
         "Escolha um evangelho (Marcos é o mais curto) e leia um capítulo por dia, junto com o devocional.",
         "Qual decisão estou tomando sem perguntar a Deus?",
         "Senhor, que a tua Palavra seja luz no meu caminho. Mostra o próximo passo e eu confio no resto."),
        ("Fé no deserto", "Habacuque 3:17-18",
         "Habacuque decide se alegrar em Deus mesmo sem fruto na figueira e sem gado no curral. Fé madura não depende de tudo "
         "dar certo. Há estações de deserto em que Deus trabalha por dentro aquilo que ainda não aparece por fora.",
         "Escreva uma oração de confiança sobre o que ainda não mudou e leia em voz alta toda segunda-feira.",
         "Eu consigo confiar em Deus mesmo que a resposta demore?",
         "Ainda que nada floresça, eu me alegro em Ti. Tu és a minha força no deserto."),
        ("Amar o próximo", "Lucas 10:36-37",
         "O bom samaritano não perguntou quem merecia ajuda; perguntou quem estava perto. Amar o próximo é prático: parar, "
         "cuidar, gastar tempo e recurso. A fé que não chega às mãos fica pela metade.",
         "Faça um gesto concreto por semana para alguém que não pode retribuir.",
         "Quem está caído perto de mim e eu tenho fingido não ver?",
         "Senhor, abre os meus olhos para quem está perto e me dá mãos dispostas a ajudar."),
        ("A esperança que chega", "Lucas 2:10-11",
         "O anúncio do Natal foi feito a pastores no turno da noite: gente comum, no meio do trabalho. A esperança de Deus não "
         "espera a vida ficar arrumada para chegar. Ela entra exatamente onde estamos e muda o sentido de tudo.",
         "Reúna a família numa noite de dezembro para ler Lucas 2 e contar uma coisa que Deus fez em 2027.",
         "Qual foi a maior prova do cuidado de Deus comigo neste ano?",
         "Jesus, obrigado por vir até nós. Encerro este ano com gratidão e entrego a Ti o próximo."),
    ]},
    "casal": {"nome": "Nós dois com Deus", "sub": "12 meses para o casamento crescer na fé", "meses": [
        ("Um cordão de três dobras", "Eclesiastes 4:12",
         "Dois são fortes, mas um cordão de três dobras não se rompe com facilidade. O terceiro fio do casamento é Deus. Casais "
         "que oram juntos não brigam menos, mas brigam diferente: sabem que há alguém maior segurando os dois.",
         "Combinem um momento fixo por semana para orar juntos, nem que sejam dois minutos de mãos dadas.",
         "O que mudaria entre nós se Deus fosse de fato o terceiro fio?",
         "Senhor, entra no nosso casamento como o fio que segura. Somos dois, mas queremos ser três."),
        ("Falar com graça", "Efésios 4:29",
         "Palavra torpe não é só palavrão; é a frase que diminui, ironiza ou fere. No casamento, uma palavra dita no calor pode "
         "durar anos. Falar com graça é escolher palavras que constroem, mesmo quando é preciso discordar.",
         "Troquem a frase “você sempre...” por “eu me sinto... quando...”. Experimentem por um mês inteiro.",
         "Qual frase minha machuca e eu repito sem perceber?",
         "Senhor, guarda a nossa boca. Que as nossas palavras edifiquem e tragam graça para quem ouve."),
        ("Ouvir de verdade", "Tiago 1:19",
         "Pronto para ouvir, tardio para falar, tardio para se irar: é a receita de Tiago para qualquer conversa difícil. "
         "Muitos conflitos do casal não são sobre o assunto, mas sobre não se sentir ouvido. Ouvir é deixar o outro terminar.",
         "Numa conversa difícil por semana, repitam com as próprias palavras o que o outro disse antes de responder.",
         "Meu cônjuge se sente ouvido por mim?",
         "Pai, ensina-nos a ouvir com paciência, a falar com calma e a não deixar a ira governar a nossa casa."),
        ("O perdão que recomeça", "Colossenses 3:13",
         "Suportar e perdoar, como o Senhor nos perdoou. Casamento é a convivência de dois pecadores que escolheram ficar. Sem "
         "perdão, cada falha vira tijolo num muro. Perdoar é derrubar o muro tijolo por tijolo, todos os dias.",
         "Antes de dormir, perguntem: “tem algo entre nós hoje?”. Resolvam ou entreguem a Deus antes de apagar a luz.",
         "Que conta antiga eu ainda cobro do meu cônjuge?",
         "Senhor, como Tu nos perdoaste, ensina-nos a perdoar um ao outro e a recomeçar sem cobrança."),
        ("Servir um ao outro", "Gálatas 5:13",
         "A liberdade cristã não é para fazer o que eu quero, mas para servir por amor. No casamento, servir é perceber a "
         "necessidade do outro antes que ele peça. Pequenos serviços diários dizem “eu te vejo” melhor que grandes presentes.",
         "Cada um faz uma tarefa que normalmente é do outro, uma vez por semana, sem anunciar.",
         "Como meu cônjuge se sente amado: palavras, tempo, presentes, ajuda ou carinho?",
         "Jesus, Tu vieste para servir. Dá-nos um coração que procura o bem do outro antes do próprio."),
        ("O amor paciente", "1 Coríntios 13:4-5",
         "O amor é paciente, bondoso, não se irrita facilmente e não guarda rancor. Esse texto não descreve sentimento; descreve "
         "atitudes. Por isso dá para escolher amar assim mesmo nos dias em que o sentimento está fraco.",
         "Leiam o texto juntos trocando a palavra “amor” pelo nome de cada um. Conversem sobre onde precisam crescer.",
         "Em que ponto do amor paciente eu tenho falhado mais?",
         "Senhor, o nosso amor é pequeno. Enche-nos do teu amor, que é paciente, bondoso e não desiste."),
        ("A oração a dois", "Mateus 18:19-20",
         "Quando dois concordam na terra, o céu se move. Orar como casal expõe o coração, e por isso dá vergonha no começo. "
         "Mas é ali que um conhece o que o outro mais teme e mais deseja. A intimidade espiritual protege as outras intimidades.",
         "Cada um ora em voz alta pelo outro uma vez por semana, citando um pedido específico.",
         "Eu sei o que meu cônjuge mais pede a Deus hoje?",
         "Pai, estamos juntos em teu nome. Concorda conosco nestes pedidos e faz da nossa casa um lugar de oração."),
        ("Fidelidade e desejo", "Cântico dos Cânticos 8:7",
         "As muitas águas não apagam o amor. A Bíblia celebra o desejo dentro do casamento e não tem vergonha dele. Fidelidade "
         "não é só não trair; é cuidar do desejo pelo próprio cônjuge, com tempo, atenção e alegria a dois.",
         "Marquem um encontro a dois por mês, sem filhos e sem celular, como no tempo de namoro.",
         "O que tem roubado o nosso tempo e a nossa alegria juntos?",
         "Senhor, guarda o nosso leito e reacende o nosso amor. Que as muitas águas não o apaguem."),
        ("O dinheiro do casal", "Lucas 14:28",
         "Quem vai construir uma torre senta antes e calcula o custo. Brigas por dinheiro raramente são sobre números; são sobre "
         "medo, controle e prioridades. Casais que conversam sobre dinheiro com calma e regularidade brigam menos por ele.",
         "Façam uma reunião mensal de 30 minutos: o que entrou, o que saiu, um sonho em comum e uma meta.",
         "Eu escondo algum gasto ou alguma dívida do meu cônjuge?",
         "Deus, tudo o que temos vem de Ti. Ensina-nos a planejar juntos, sem medo e sem segredos."),
        ("Deixar e unir", "Gênesis 2:24",
         "Deixar pai e mãe e unir-se: a primeira lei do casamento fala de prioridade. Família de origem merece honra, mas o "
         "casamento vem antes. Limites saudáveis com parentes protegem o casal sem desonrar ninguém.",
         "Conversem sobre um limite que precisam combinar com a família de algum dos dois e decidam juntos.",
         "Alguém de fora tem mais voz no nosso casamento do que deveria?",
         "Senhor, honramos as nossas famílias, mas escolhemos um ao outro. Une-nos como uma só carne."),
        ("Casa na rocha", "Mateus 7:24-25",
         "A chuva cai sobre as duas casas; a diferença está no alicerce. Toda família passa por crise: doença, desemprego, perda, "
         "decepção. Casais que constroem sobre a Palavra balançam, mas não caem.",
         "Escrevam juntos três decisões que vocês tomam em qualquer crise (por exemplo: não dormir brigados, pedir ajuda, orar).",
         "Sobre o que a nossa casa está construída hoje?",
         "Jesus, Tu és a rocha. Firma a nossa casa em Ti, para que as tempestades não nos derrubem."),
        ("Gratidão pelo outro", "Filipenses 1:3",
         "Paulo agradece a Deus toda vez que se lembra dos amigos. No casamento, a convivência faz a gente reparar mais nos "
         "defeitos que nas virtudes. Agradecer pelo cônjuge, em voz alta e na frente dos outros, renova o olhar.",
         "Escreva uma carta ao seu cônjuge com dez motivos de gratidão por ele em 2027 e entregue no Natal.",
         "Quando foi a última vez que agradeci a Deus pelo meu cônjuge em voz alta?",
         "Obrigado, Senhor, pela pessoa que colocaste ao meu lado. Abençoa a nossa história no ano que vem."),
    ]},
    "ministerio": {"nome": "Servir a Deus", "sub": "12 meses para quem serve na igreja, no ministério e no chamado", "meses": [
        ("Eis-me aqui", "Isaías 6:8",
         "Isaías só disse “eis-me aqui” depois de ver a santidade de Deus e reconhecer a própria pequenez. Todo chamado começa "
         "na presença, não na agenda. Quem serve sem estar com Deus logo serve a si mesmo.",
         "Antes de cada compromisso no ministério este mês, ore cinco minutos sozinho, sem pedir nada pelo evento.",
         "Eu tenho servido a partir da presença de Deus ou da pressão da agenda?",
         "Senhor, eis-me aqui. Antes de fazer qualquer coisa para Ti, quero estar contigo."),
        ("Servir como Jesus", "Marcos 10:45",
         "O Filho do Homem não veio para ser servido, mas para servir. Na igreja, é fácil confundir serviço com posição. Jesus "
         "inverte a lógica: grande é quem lava os pés, não quem senta à cabeceira.",
         "Faça neste mês um serviço que ninguém vê: limpar, arrumar, visitar, ligar para quem sumiu.",
         "Eu ainda serviria se ninguém soubesse o meu nome?",
         "Jesus, Tu serviste até a cruz. Tira de mim a vontade de aparecer e me dá alegria em servir escondido."),
        ("Muitos dons, um corpo", "1 Coríntios 12:4-7",
         "Os dons são diferentes, mas o Espírito é o mesmo. Ninguém tem todos, e ninguém tem nenhum. Comparar o seu dom com o "
         "dos outros paralisa; reconhecer o próprio lugar no corpo liberta para servir com alegria.",
         "Pergunte a três pessoas da sua comunidade em que elas veem você sendo útil. Anote as respostas.",
         "Qual dom Deus me deu e eu tenho escondido por medo ou comparação?",
         "Espírito Santo, mostra o meu lugar no corpo e me ajuda a servir com o dom que Tu me deste."),
        ("Fiel no pouco", "Lucas 16:10",
         "Quem é fiel no pouco também é no muito. O ministério se constrói em tarefas pequenas feitas bem: chegar no horário, "
         "preparar a aula, responder a mensagem. Deus confia o muito a quem cuida do pouco sem reclamar.",
         "Escolha uma tarefa pequena do seu serviço e faça com excelência total durante o mês.",
         "Que tarefa pequena eu tenho feito de qualquer jeito porque acho que não importa?",
         "Senhor, quero ser fiel no pouco. Que eu faça cada pequena coisa como se fosse para Ti."),
        ("Não desanimar", "Gálatas 6:9",
         "Não nos cansemos de fazer o bem, porque no tempo certo colheremos. Cansaço no ministério é real: gente que não muda, "
         "críticas, falta de reconhecimento. A colheita tem o tempo de Deus, que quase nunca é o nosso.",
         "Escreva o nome de três pessoas que foram abençoadas pelo seu serviço. Releia quando bater o desânimo.",
         "O que tem me cansado mais: o trabalho ou a falta de resultado visível?",
         "Senhor, renova as minhas forças. Que eu continue semeando, confiando que a colheita é tua."),
        ("Coração e não palco", "Mateus 6:1",
         "Jesus alerta contra fazer o bem para ser visto. No ministério, a tentação do palco é sutil: o elogio, a foto, o cargo. "
         "O que Deus recompensa é o coração por trás do serviço, não o tamanho do público.",
         "Ao fim de cada semana, pergunte: “por que eu fiz isso?”. Seja honesto e entregue a Deus o que encontrar.",
         "Quanto do meu serviço depende do aplauso?",
         "Pai, purifica as minhas intenções. Que eu sirva para te agradar, não para ser visto."),
        ("Liderar servindo", "João 13:14-15",
         "Jesus lavou os pés dos discípulos e disse: façam o mesmo. Liderança cristã não é mandar; é ir na frente servindo. "
         "Quem lidera assim forma pessoas, não seguidores.",
         "Se você lidera alguém, pergunte a cada pessoa da equipe como pode ajudá-la neste mês e cumpra.",
         "As pessoas que eu lidero crescem perto de mim ou só obedecem?",
         "Jesus, Tu és o Mestre que lava os pés. Ensina-me a liderar como Tu."),
        ("Para que sejam um", "João 17:21",
         "A oração de Jesus antes da cruz foi pela unidade dos que creem. Divisão, fofoca e partidos dentro da igreja enfraquecem "
         "o testemunho. Unidade não é pensar igual em tudo; é amar e servir juntos apesar das diferenças.",
         "Procure alguém do ministério com quem você tem atrito e convide para um café, sem pauta.",
         "Eu tenho sido ponte ou muro na minha comunidade?",
         "Senhor, faz de nós um, como Tu és um com o Pai. Começa por mim."),
        ("Manejar bem a Palavra", "2 Timóteo 2:15",
         "Paulo pede a Timóteo que se apresente a Deus como obreiro aprovado, que maneja bem a Palavra. Ensinar exige estudar. "
         "Quem só repete o que ouviu não aprofunda; quem estuda alimenta a si e aos outros.",
         "Estude um livro curto da Bíblia (Filipenses, por exemplo) com um comentário ou uma boa Bíblia de estudo.",
         "Quanto do que eu ensino eu realmente estudei?",
         "Senhor, dá-me fome da tua Palavra e sabedoria para ensiná-la com fidelidade."),
        ("Luz que se vê", "Mateus 5:16",
         "Jesus diz que a luz deve brilhar para que vejam as boas obras e glorifiquem o Pai. Evangelizar começa no jeito de "
         "trabalhar, de tratar as pessoas, de reagir à injustiça. A pregação mais ouvida é a vida.",
         "Ore todos os dias por três pessoas que ainda não conhecem Jesus e procure servi-las de forma prática.",
         "O que as pessoas do meu trabalho aprendem sobre Deus olhando para mim?",
         "Jesus, que a minha vida seja luz. Usa-me para atrair pessoas a Ti."),
        ("Aos pequeninos", "Mateus 25:40",
         "O que fizermos a um destes pequeninos, fazemos a Jesus. O ministério verdadeiro alcança quem não tem nada a oferecer "
         "em troca: o pobre, o doente, o preso, a criança. É ali que Jesus disse que estaria.",
         "Participe neste mês de uma ação com quem precisa: visita, doação, refeição, hospital ou asilo.",
         "Quem são os pequeninos perto de mim?",
         "Senhor, abre os meus olhos para te ver nos pequeninos e as minhas mãos para servi-los."),
        ("O descanso do servo", "Marcos 6:31",
         "Depois de uma missão intensa, Jesus chama os discípulos para descansar num lugar à parte. Até o Filho de Deus "
         "parava. Servo esgotado não serve bem; descansar também é obediência.",
         "Tire uma semana de dezembro sem compromissos de ministério, combinada com a liderança, para descansar e orar.",
         "Eu tenho tratado o descanso como preguiça?",
         "Jesus, obrigado pelo ano de serviço. Recebo o teu convite para descansar contigo."),
    ]},
    "financas": {"nome": "Finanças e trabalho com Deus", "sub": "12 meses para cuidar do dinheiro com fé e sabedoria", "meses": [
        ("Tudo é de Deus", "Salmos 24:1",
         "Do Senhor é a terra e tudo o que nela existe. Quando o dinheiro deixa de ser “meu” e passa a ser “confiado a mim”, "
         "a relação com ele muda: menos ansiedade para ter, mais responsabilidade para cuidar.",
         "Anote todos os gastos do mês, até o cafezinho. Não é para se culpar, é para enxergar.",
         "Eu trato o meu dinheiro como dono ou como administrador?",
         "Senhor, tudo o que tenho é teu. Ensina-me a administrar com fidelidade o que confiaste a mim."),
        ("Aprender a ter contentamento", "Filipenses 4:11-12",
         "Paulo aprendeu a viver com pouco e com muito. Contentamento não é conformismo; é não deixar que o saldo da conta defina "
         "a paz. Quem não aprende a ser grato com pouco raramente será grato com muito.",
         "Fique 30 dias sem comprar nada que não seja necessário. Anote quanto economizou.",
         "Quanto eu precisaria ter para me sentir em paz? Esse número já mudou antes?",
         "Pai, ensina-me o segredo do contentamento. Que a minha paz esteja em Ti, não no que eu tenho."),
        ("Planejar com sabedoria", "Provérbios 21:5",
         "Os planos do diligente levam à fartura; a pressa leva à falta. Orçamento não é falta de fé, é mordomia. Deus abençoa o "
         "plano feito com oração, não a compra por impulso.",
         "Monte um orçamento simples: renda, gastos fixos, dízimo ou oferta, reserva e o que sobra para viver.",
         "Quantas compras do último mês foram por impulso?",
         "Senhor, dá-me sabedoria para planejar e disciplina para cumprir o que planejei."),
        ("Sair das dívidas", "Provérbios 22:7",
         "Quem toma emprestado é servo de quem empresta. Dívida cara rouba liberdade, paz e até o sono. Sair dela exige "
         "honestidade, um plano e paciência, mas é possível, um passo de cada vez.",
         "Liste todas as dívidas com juros. Comece pagando a de juros mais altos e negocie as outras.",
         "Que dívida eu tenho evitado olhar?",
         "Deus, eu quero ser livre. Dá-me coragem para encarar as minhas dívidas e um caminho para sair delas."),
        ("Trabalho como culto", "Colossenses 3:23",
         "Tudo o que fizerem, façam de coração, como para o Senhor. O trabalho não é castigo nem só fonte de renda: é lugar de "
         "servir a Deus. Quem trabalha assim muda o ambiente, mesmo sem dizer nada.",
         "Antes de começar o expediente, ore um minuto pelo seu trabalho, pelos colegas e pelos clientes.",
         "Eu trabalho do mesmo jeito quando o chefe não está olhando?",
         "Senhor, que o meu trabalho seja oferta para Ti. Faz de mim um bom profissional e um bom testemunho."),
        ("Mão aberta", "2 Coríntios 9:7",
         "Deus ama quem dá com alegria. Generosidade não depende de ter muito; depende de um coração que confia. Mão fechada "
         "segura pouco; mão aberta recebe e repassa.",
         "Separe um valor fixo do mês, por menor que seja, para ajudar alguém ou uma obra, e entregue com alegria.",
         "Eu dou com alegria ou por obrigação?",
         "Pai, Tu deste o teu Filho. Faz do meu coração um coração generoso."),
        ("Guardar-se da ganância", "Lucas 12:15",
         "A vida de alguém não consiste na quantidade de bens que possui. Jesus conta a parábola do rico que construiu celeiros "
         "maiores e morreu naquela noite. Ter não é pecado; viver para acumular é que esvazia a alma.",
         "Doe ou venda três coisas que você não usa há mais de um ano.",
         "Qual coisa eu desejo tanto que já tira a minha paz?",
         "Senhor, guarda o meu coração da ganância. Que eu seja rico para contigo."),
        ("A lição da formiga", "Provérbios 6:6-8",
         "A formiga prepara no verão o que vai comer no inverno, sem que ninguém mande. Reserva de emergência é sabedoria "
         "bíblica: protege a família e evita a dívida quando o imprevisto chega.",
         "Abra uma reserva separada e guarde um valor todo mês, começando pequeno. A meta é chegar a três meses de gastos.",
         "Se a minha renda parasse hoje, quanto tempo a minha família aguentaria?",
         "Deus, dá-me a sabedoria da formiga para preparar hoje o que vou precisar amanhã."),
        ("Balança justa", "Provérbios 11:1",
         "Balança enganosa é abominação ao Senhor, mas o peso justo é o seu prazer. Honestidade no negócio, no imposto, no troco "
         "e no preço é parte da fé. Lucro desonesto sai caro.",
         "Revise o seu trabalho ou negócio procurando um ponto em que você tem sido menos honesto do que devia, e corrija.",
         "Existe algum “jeitinho” no meu trabalho que eu não faria na frente de Jesus?",
         "Senhor, quero ser justo em tudo. Que o meu ganho seja limpo diante de Ti."),
        ("Não andem ansiosos", "Mateus 6:31-33",
         "O que comer, o que beber, o que vestir: Jesus conhece essa ansiedade e responde com uma ordem de prioridade: buscar "
         "primeiro o Reino. A ansiedade com dinheiro diminui quando a confiança em Deus vai para o primeiro lugar.",
         "Toda vez que bater ansiedade por dinheiro neste mês, pare, ore e escreva uma ação prática que está ao seu alcance.",
         "Minha ansiedade com dinheiro tem me feito confiar mais em mim ou em Deus?",
         "Pai, Tu sabes do que eu preciso. Busco primeiro o teu Reino e entrego a Ti a minha ansiedade."),
        ("Multiplicar os talentos", "Mateus 25:21",
         "O servo fiel multiplicou o que recebeu e ouviu: “muito bem”. Deus não pede o que você não tem, mas espera que você "
         "faça render o que tem: tempo, habilidade, dinheiro, oportunidade.",
         "Escolha uma habilidade para aprender ou melhorar e invista uma hora por semana nela.",
         "Que talento eu enterrei por medo de errar?",
         "Senhor, não quero enterrar o que me deste. Ajuda-me a multiplicar com coragem e fidelidade."),
        ("Uma herança que fica", "Provérbios 13:22",
         "O homem bom deixa herança para os filhos dos seus filhos. Herança não é só dinheiro: é exemplo, valores, fé e uma vida "
         "financeira organizada. Quem cuida bem hoje abençoa gerações.",
         "Converse com a família sobre o que aprenderam com dinheiro em 2027 e definam uma meta juntos para 2028.",
         "Que herança, além do dinheiro, eu estou deixando?",
         "Deus, que a minha vida financeira seja bênção para os meus filhos e netos. Obrigado pelo cuidado deste ano."),
    ]},
}

TRADICOES = {
    "catolica": {
        "nome": "Católica",
        "biblia": "Use uma Bíblia católica (CNBB, Ave-Maria, Jerusalém ou Pastoral). Ela tem 73 livros, com Tobias, Judite, Sabedoria, Eclesiástico, Baruc e os Macabeus.",
        "como": ["Comece com o sinal da cruz: em nome do Pai, do Filho e do Espírito Santo.",
                 "Leia a passagem devagar, como na Lectio Divina: leitura, meditação, oração e contemplação.",
                 "Leia a reflexão do dia e faça a oração com as suas palavras.",
                 "Termine com um Pai-Nosso, uma Ave-Maria e um Glória ao Pai."],
        "pratica": "Una o devocional à vida da Igreja: a missa de domingo, a confissão, o terço em família e a liturgia diária, que traz as leituras de cada dia.",
        "fecho": "Por Cristo, nosso Senhor. Amém.",
        "extra": ("Sabedoria 3:1", "A vida dos justos está nas mãos de Deus, e nenhum tormento os atingirá."),
    },
    "evangelica": {
        "nome": "Evangélica",
        "biblia": "Use a tradução que a sua igreja usa (Almeida Revista e Atualizada, NAA, NVI ou NVT). Para estudar, uma Bíblia de estudo ajuda muito.",
        "como": ["Comece pedindo que o Espírito Santo abra o seu entendimento.",
                 "Leia a passagem na sua Bíblia e marque o versículo que mais falou com você.",
                 "Leia a reflexão do dia e ore com as suas palavras: adoração, confissão, gratidão e pedidos.",
                 "Anote a resposta da pergunta e compartilhe na célula, no pequeno grupo ou com um irmão de confiança."],
        "pratica": "Una o devocional à vida da igreja: culto, célula ou pequeno grupo, Santa Ceia, dízimos e ofertas e um plano de leitura bíblica anual.",
        "fecho": "Em nome de Jesus. Amém.",
        "extra": ("Romanos 10:17", "A fé vem pelo ouvir, e o ouvir pela Palavra de Cristo."),
    },
    "pentecostal": {
        "nome": "Pentecostal",
        "biblia": "Use a tradução da sua igreja (Almeida Revista e Corrigida, ARA, NAA ou NVI).",
        "como": ["Comece com um louvor, cantado ou em silêncio, e convide o Espírito Santo.",
                 "Leia a passagem em voz alta e declare a promessa sobre a sua vida.",
                 "Leia a reflexão e ore com fé, com clamor e com liberdade no Espírito.",
                 "Termine agradecendo como quem já recebeu e anote o que Deus falou."],
        "pratica": "Una o devocional à vida da igreja: culto, círculo de oração, vigílias, jejum combinado com a liderança e o batismo no Espírito Santo.",
        "fecho": "No poder do Espírito Santo, em nome de Jesus. Amém.",
        "extra": ("Atos 1:8", "Vocês receberão poder quando o Espírito Santo descer sobre vocês, e serão minhas testemunhas."),
    },
    "ortodoxa": {
        "nome": "Ortodoxa",
        "biblia": "Use uma Bíblia que traga os livros deuterocanônicos, lidos na tradição ortodoxa, e acompanhe as leituras do calendário litúrgico.",
        "como": ["Comece diante de um ícone, com o sinal da cruz e o Trisagion: Santo Deus, Santo Forte, Santo Imortal, tende piedade de nós.",
                 "Leia a passagem em silêncio e repita a frase que mais tocou o seu coração.",
                 "Leia a reflexão e reze a Oração de Jesus algumas vezes, com calma.",
                 "Termine pedindo a intercessão da Mãe de Deus e dos santos."],
        "pratica": "Una o devocional à vida da Igreja: a Divina Liturgia, os jejuns do calendário, a confissão e a oração da manhã e da noite.",
        "fecho": "Pelas orações dos nossos santos pais, Senhor Jesus Cristo, nosso Deus, tem piedade de nós. Amém.",
        "extra": ("Salmos 51:10", "Cria em mim, ó Deus, um coração puro e renova em mim um espírito reto."),
    },
    "cristao": {
        "nome": "Cristã",
        "biblia": "Use a Bíblia que você tem em casa ou um aplicativo de Bíblia. O importante é ler um pouco todo dia.",
        "como": ["Comece com uma frase simples: “Deus, estou aqui”.",
                 "Leia a passagem na sua Bíblia.",
                 "Leia a reflexão do dia e converse com Deus com as suas palavras, sem fórmula.",
                 "Anote a resposta da pergunta e uma coisa pela qual você agradece."],
        "pratica": "Procure uma comunidade cristã onde você se sinta em casa: fé cresce melhor junto de outras pessoas.",
        "fecho": "Em nome de Jesus. Amém.",
        "extra": ("João 3:16", "Deus amou tanto o mundo que deu o seu Filho, para que quem nele crê tenha a vida eterna."),
    },
}


def tema(r: dict) -> str:
    t = str(r.get("tema") or "")
    if t in TEMAS:
        return t
    return "casal" if r.get("para_quem") == "casal" else ("financas" if r.get("momento") == "financas" else "individual")


def tradicao(r: dict) -> str:
    t = str(r.get("tradicao") or "")
    return t if t in TRADICOES else "cristao"
