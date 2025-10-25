'''
Autor: Felipe Vieira Aquino
Componente Curricular: Algoritmos I
Concluido em: 08/09/2025
Declaro que este código foi elaborado por mim de forma individual e não contém nenhum
trecho de código de outro colega ou de outro autor, tais como provindos de livros e
apostilas, e páginas ou documentos eletrônicos da Internet. Qualquer trecho de código
de outra autoria que não a minha está destacado com uma citação para o autor e a fonte
do código, e estou ciente que estes trechos não serão considerados para fins de avaliação.'''

#MENU
print("<MENU>")
print("1 - MEGA-SENA")
print("2 - QUINA")
print("3 - LOTOFÁCIL")
print("4 - SORTEIOS ESPECIAIS")
print("5 - ESTATÍSTICAS GERAIS")


opção=input("Digite a sua escolha de loteria:")
while not opção.isdigit():
    print("digite apenas os números solicitados")
    opção=input("Digite a sua escolha de loteria:")




#Variáveis Mega sena
Contador_Quantidade_Mega_Sena=1
Acumulador_para_concursos_finais_0_5=0
Mega_Virada=0
Acumulador_Valor_Sena=0
Acumulador_Valor_Quina=0
Acumulador_Valor_Quadra=0

#Variáveis Mega sena-estatísticas gerais
Valor_Médio_premios_Mega_sena=0
Seguridade_social=0
Fundo_Nacional_cultura=0
comite_olimpico=0
fundo_penitenciario=0
fundo_nacional=0
custos_operacionais=0
outros_encargos=0

#variáveis quina
Acumulador_Valor_quina_quina=0
Acumulador_Valor_quadra_quina=0
Acumulador_Valor_Terno=0
Acumulador_para_concursos_concursos_finais_5=0
Contador_Quantidade_QUINA=1
Quina_SJ=0
Acumulador_para_próximo_concurso=0

#variáveis quina-estatisticas gerais
Valor_Médio_premios_quina=0
Seguridade_social_quina=0
Fundo_Nacional_cultura_quina=0
comite_olimpico_quina=0
fundo_penitenciario_quina=0
fundo_nacional_quina=0
custos_operacionais_quina=0
outros_encargos_quina=0


#variáveis lotofacil
Acumulador_para_concursos_concursos_finais_0=0
contador_quantidade_lotofacil=1
Acumulador_premios_principais=0
Acumulador_premiação_fixa=0
Acumulador_Lotofacil_indepedencia=0

#variáveis lotofacil-estatisticas gerais
Valor_Médio_premios_lotofácil=0
Seguridade_social_lotofácil=0
Fundo_Nacional_cultura_lotofacil=0
comite_olimpico_lotofacil=0
fundo_penitenciario_lotofacil=0
fundo_nacional_lotofacil=0
custos_operacionais_lotofacil=0
outros_encargos_lotofacil=0
                        



while opção <= "5":
    match opção:
        case "1":  
            #critérios de distribuição MEGA SENA
            
            print("VOCÊ DESEJA VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO DA MEGA-SENA?")
            print("1 - SIM")
            print("2 - NÃO")
            sub_critérios_distribuição_mega_sena=input()
            while sub_critérios_distribuição_mega_sena != "1" and sub_critérios_distribuição_mega_sena !="2":
                print("VOCÊ DESEJA VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO DA MEGA-SENA?")
                print("1 - SIM")
                print("2 - NÃO")
                sub_critérios_distribuição_mega_sena=input("")

            
            match  sub_critérios_distribuição_mega_sena:
                case "1":
                    print("VOCÊ ESCOLHEU VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO")
                    print()
                    print("    DESTINAÇÃO:\t\t\t\t\tPERCENTUAL SOBRE A ARRECADAÇÃO TOTAL:")
                    print("-PRÊMIO BRUTO TOTAL\t\t\t\t\t\t46%")
                    print("-SENA\t\t\t\t\t\t\t35% DO PRÊMIO BRUTO")
                    print("-QUINA\t\t\t\t\t\t\t19% DO PREMIO BRUTO")
                    print("-QUADRA\t\t\t\t\t\t\t19% DO PRÊMIO BRUTO")
                    print("-ACUMULO PARA CONCURSOS\t\t\t\t\t22% DO PREMIO BRUTO \n FINAIS 0 OU 5")
                    print("-MEGA VIRADA\t\t\t\t\t\t5% DO PREMIO BRUTO")
                    print("-SEGURIDADE SOCIAL\t\t\t\t\t\t17,32%")
                    print("-FUNDO NACIONAL DE CULTURA\t\t\t\t\t3%")
                    print("-COMITÊ OLÍMPICO\t\t\t\t\t\t1,7%")
                    print("-FUNDO PENITENCIÁRIO NACIONAL\t\t\t\t\t3,14%")
                    print("-FUNDO NACIONAL DE SEGURANÇA PÚBLICA\t\t\t\t9,26%")
                    print("-CUSTOS OPERACIONAIS\t\t\t\t\t\t9,57%")
                    print("-OUTROS ENCARGOS E TAXAS LEGAIS\t\t\t\t\t10,01%")
                    print()
                
                case "2":
                    print("-VOCÊ ESCOLHEU NÃO VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO")
                    print()
                    
                case _:
                    print("opção inválida")

                
                    
                    

            print(f"VOCÊ ESCOLHEU MEGA-SENA DE NUMERO {Contador_Quantidade_Mega_Sena}")
            print()
            Valor_aposta=input(">>>DIGITE QUANTO CUSTA A APOSTA:")
            while not Valor_aposta.replace(".","",1).isdigit():
                print("digite o valor na forma de dinheiro")
                Valor_aposta=input(">>>DIGITE QUANTO CUSTA A APOSTA:")
            
            Valor_aposta=float(Valor_aposta)

            Numero_apostas=input(">>>DIGITE QUANTAS APOSTAS FORAM FEITAS:")
            while not Numero_apostas.isdigit():
                print("digite apenas numeros inteiros")
                Numero_apostas=input(">>>DIGITE QUANTAS APOSTAS FORAM FEITAS:")

            Numero_apostas=int(Numero_apostas)

            Ganhadores_sena=input(">>>DIGITE QUANTOS GANHARAM A SENA (6 ACERTOS):")
            while not Ganhadores_sena.isdigit():
                print("digite apenas numeros inteiros")
                Ganhadores_sena=input(">>>DIGITE QUANTOS GANHARAM A SENA (6 ACERTOS):")

            Ganhadores_sena=int(Ganhadores_sena)

            Ganhadores_quina=input(">>>DIGITE QUANTOS GANHARAM A QUINA (5 ACERTOS):")
            while not Ganhadores_quina.isdigit():
                print("digite apenas numeros inteiros")
                Ganhadores_quina=input(">>>DIGITE QUANTOS GANHARAM A QUINA (5 ACERTOS):")
            
            Ganhadores_quina=int(Ganhadores_quina)

            Ganhadores_quadra=input(">>>DIGITE QUANTOS GANHARAM A QUADRA (4 ACERTOS):")
            while not  Ganhadores_quadra.isdigit():
                print("digite apenas numeros inteiros")
                Ganhadores_quadra=input(">>>DIGITE QUANTOS GANHARAM A QUADRA (4 ACERTOS):")

            Ganhadores_quadra=int(Ganhadores_quadra)
        
            #Variáveis Mega-Sena
            Valor_Premio_total=Numero_apostas*Valor_aposta
            Valor_Premio_Bruto= Valor_Premio_total * 0.46 + Acumulador_Valor_Sena+Acumulador_Valor_Quadra+Acumulador_Valor_Quina

            #condicionais concursos finalizados em 0 e 5
            if Contador_Quantidade_Mega_Sena % 5 == 0:
                Valor_Premio_Bruto += Acumulador_para_concursos_finais_0_5
                Acumulador_para_concursos_finais_0_5=0
            
            
            Valor_para_concursos_finais_0_5 = Valor_Premio_Bruto * 0.22
            Acumulador_para_concursos_finais_0_5 += Valor_para_concursos_finais_0_5
            
            #Premiações individuais

            Valor_Sena=Valor_Premio_Bruto * 0.35
            Valor_Quina=Valor_Premio_Bruto * 0.19
            Valor_Quadra=Valor_Premio_Bruto * 0.19
            Valor_Mega_Virada=Valor_Premio_Bruto * 0.05
            numero_total_ganhadores=Ganhadores_quadra+Ganhadores_quina+Ganhadores_sena
            Contador_Quantidade_Mega_Sena += 1
            Mega_Virada +=Valor_Mega_Virada


            #variaveis estatísticas individuais

            Valor_Médio_premios_Mega_sena=(Valor_Sena+Valor_Quina+Valor_Quadra)/(Ganhadores_sena+Ganhadores_quina+Ganhadores_quadra) 
            Seguridade_social=Valor_Premio_total*0.1732
            Fundo_Nacional_cultura=Valor_Premio_total*0.03
            comite_olimpico=Valor_Premio_total*0.017
            fundo_penitenciario=Valor_Premio_total*0.0314
            fundo_nacional=Valor_Premio_total*0.0957
            custos_operacionais=Valor_Premio_total*0.0957
            outros_encargos=Valor_Premio_total*0.1001
           
           

          #Condicionais para calculo do valor final das faixas de ganhadores
            if Ganhadores_sena > 0:
                Valor_final_Sena=Valor_Sena / Ganhadores_sena
            else:
                Valor_final_Sena = 0
            if Ganhadores_quina > 0:
                Valor_final_Quina = Valor_Quina / Ganhadores_quina
            else:
                Valor_final_Quina = 0
            if Ganhadores_quadra > 0:
                 Valor_final_Quadra = Valor_Quadra / Ganhadores_quadra
            else:
                Valor_final_Quadra = 0


        

           
            
            print(f"VOCÊ ESCOLHEU MEGA-SENA DE NUMERO {Contador_Quantidade_Mega_Sena}")

            
            
            #condicionais sena
            if numero_total_ganhadores>Numero_apostas:
                print("ERRO NO PROGRAMA,O NÚMERO DE GANHADORES NÃO PODE SER MAIOR QUE O NÚMERO DE APOSTAS")
            elif Ganhadores_sena > Numero_apostas:
                print("Número de ganhadores da sena é inválido,pois o número de ganhadores não pode ser maior que o numero de apostas")
            elif Ganhadores_sena > 0:
                print(f"Cada ganhador da sena recebe {Valor_final_Sena:.2f} reais")
            elif Ganhadores_sena == 0:
                print("como não houveram ganhadores da sena,o premio foi acumulado para o premio bruto da próxima mega-sena")
                Acumulador_Valor_Sena += Valor_Sena
            else:
                print("Numero de ganhadores invalido!,digite um numero maior ou igual a zero")

            #condicionais quina
            if numero_total_ganhadores>Numero_apostas:
                print("ERRO NO PROGRAMA,O NÚMERO DE GANHADORES NÃO PODE SER MAIOR QUE O NÚMERO DE APOSTAS")
            elif Ganhadores_quina > Numero_apostas:
                print("Número de ganhadores da quina é inválido,pois o número de ganhadores não pode ser maior que o número de apostas")
            elif Ganhadores_quina > 0:
                print(f"Cada ganhador da quina recebe {Valor_final_Quina:.2f} reais")
            elif Ganhadores_quina == 0:
                print("como não houveram ganhadores da quina,o premio foi acumulado para o premio bruto da próxima mega-sena")
                Acumulador_Valor_Quina += Valor_Quina
            else:
                print("Numero de ganhadores invalido!,digite um numero maior ou igual a zero.")

            #condicionais quadra
            if numero_total_ganhadores>Numero_apostas:
                print("ERRO NO PROGRAMA,O NÚMERO DE GANHADORES NÃO PODE SER MAIOR QUE O NÚMERO DE APOSTAS")
            elif Ganhadores_quadra > Numero_apostas:
                print("Número de ganhadores da quadra é inválido,pois o número de ganhadores não pode ser maior que o número de apostas")
            elif Ganhadores_quadra > 0:
                print(f"Cada ganhador da quadra recebe {Valor_final_Quadra:.2f} reais")
                print()
            elif Ganhadores_quadra == 0:
                print("como não houveram ganhadores da quadra,o premio foi acumulado para o premio bruto da próxima mega-sena")
                Acumulador_Valor_Quadra += Valor_Quadra
            else:
                print("Numero de ganhadores invalido!,digite um numero maior ou igual a zero.")

           

            #condicionais sub-menu para solicitar calculo do valor dos premios
            if numero_total_ganhadores <= Numero_apostas:
                print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                print("1 - SIM")
                print("2 - NÃO")
                sub_menu_solicitar_caluclo_mega_sena=input("")
                while sub_menu_solicitar_caluclo_mega_sena != "1" and sub_menu_solicitar_caluclo_mega_sena !="2":
                    print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                    print("1 - SIM")
                    print("2 - NÃO")
                    sub_menu_solicitar_caluclo_mega_sena=input("")

                match sub_menu_solicitar_caluclo_mega_sena:
                    case "1":
                        print(f"calculo para Sena:{Valor_Premio_Bruto}*0.35/{Ganhadores_sena}={Valor_final_Sena:.2f}")
                        print(f"calculo para Quina:{Valor_Premio_Bruto}*0.19/{Ganhadores_quina}={Valor_final_Quina:.2f}")
                        print(f"calculo para Sena:{Valor_Premio_Bruto}*0.19/{Ganhadores_quadra}={Valor_final_Quadra:.2f}")
                        print()
                    case"2":
                        print("você escolheu não solicitar o calculo dos prêmios")
                        print()
                    case _ :
                        print("opção inválida")



                #SUB MENU ESTATÍSTICAS INDIVIDUAIS
                print()
                print("VOCÊ DESEJA VISUALIZAR AS ESTATÍSTICAS INDIVIDUAIS")
                print("1 - SIM")
                print("2 - NÃO")
                sub_solicitar_estatísticas_individuais=input("")
                while sub_solicitar_estatísticas_individuais != "1" and sub_solicitar_estatísticas_individuais !="2":
                    print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                    print("1 - SIM")
                    print("2 - NÃO")
                    sub_solicitar_estatísticas_individuais=input("")

                match sub_solicitar_estatísticas_individuais:
                
                    case "1":
                        print("VOCÊ ESCOLHEU VISUALIZAR ESTATÍSTICAS INDIVIDUAIS") 
                        
                        #Variávei estatisticas individuais
                        print()
                        print("ESTATÍSTICAS INDIVIDUAIS MEGA-SENA")
                        print(f"VALOR TOTAL ARRECADADO={Valor_Premio_total:.2f}")
                        print(f"VALOR MÉDIO DOS PRÊMIOS={Valor_Médio_premios_Mega_sena:.2f}")
                        print(f"PREMIO BRUTO TOTAL={Valor_Premio_Bruto:.2f}")
                        print(f"SENA={Valor_Sena:.2f}")
                        print(f"QUINA={Valor_Quina:.2f}")
                        print(f"QUADRA={Valor_Quadra:.2f}")
                        print(f"ACUMULA PARA CONCURSOS FINAS 0 OU 5={Valor_para_concursos_finais_0_5:.2f}")
                        print(f"MEGA VIRADA={Valor_Mega_Virada:.2f}")
                        print(f"SEGURIDADE SOCIAL={Seguridade_social:.2f}")
                        print(f"FUNDO NACIONAL DE CULTURA={Fundo_Nacional_cultura:.2f}")
                        print(f"COMITÊ OLIMPICO E PARALÍMPICO={comite_olimpico:.2f}")
                        print(f"FUNDO PENITENCIÁRIO NACIONAL={fundo_penitenciario:.2f}")
                        print(f"FUNDO NACIONAL DE SEGURANÇA PÚBLICA={fundo_nacional:.2f}")
                        print(f"CUSTOS OPERACIONAIS={custos_operacionais:.2f}")
                        print(f"OUTROS ENCARGOS E TAXAS LEGAIS={outros_encargos:.2f}")
                    case"2":
                        print("você escolheu não solicitar o calculo dos prêmios")
                        print()
                    case _ :
                        print("opção inválida")
                

        #QUINA
        case "2":
            print("VOCÊ ESCOLHEU QUINA")

            print("VOCÊ DESEJA VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO DA QUINA?")
            print("1 - SIM")
            print("2 - NÃO")
            sub_solicitar_critérios_quina=input("")
            while sub_solicitar_critérios_quina !="1" and  sub_solicitar_critérios_quina !="2":
                print("VOCÊ DESEJA VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO DA QUINA?")
                print("1 - SIM")
                print("2 - NÃO")
                print("digite apenas 1 ou 2")
                sub_solicitar_critérios_quina=input("")

            
            match sub_solicitar_critérios_quina:
                case "1":
                    print("VOCÊ ESCOLHEU VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO DA QUINA")
                    print()
                    print("    DESTINAÇÃO:\t\t\t\t\tPERCENTUAL SOBRE A ARRECADAÇÃO TOTAL:")
                    print("-PRÊMIO BRUTO TOTAL\t\t\t\t\t\t50%")
                    print("-QUINA\t\t\t\t\t\t\t35% DO PRÊMIO BRUTO")
                    print("-QUADRA\t\t\t\t\t\t\t15% DO PREMIO BRUTO")
                    print("-TERNO\t\t\t\t\t\t\t10% DO PRÊMIO BRUTO")
                    print("-QUINA DE SÃO JOÃO\t\t\t\t\t15% DO PREMIO BRUTO ")
                    print("-ACUMULO PARA CONCURSOS\t\t\t\t\t15% DO PREMIO BRUTO \n FINAL 5")
                    print("-ACUMULO PARA PRÓXIMO CONCURSO\t\t\t\t10% DO PRÊMIO BRUTO")
                    print("-SEGURIDADE SOCIAL\t\t\t\t\t\t17,32%")
                    print("-FUNDO NACIONAL DE CULTURA\t\t\t\t\t3%")
                    print("-COMITÊ OLIMPICO E PARALÍMPICO\t\t\t\t\t1,7%")
                    print("-FUNDO PENITENCIÁRIO NACIONAL\t\t\t\t\t3,14%")
                    print("-FUNDO NACIONAL DE SEGURANÇA PÚBLICA\t\t\t\t9,26%")
                    print("-CUSTOS OPERACIONAIS\t\t\t\t\t\t9,57%")
                    print("-OUTROS ENCARGOS E TAXAS LEGAIS\t\t\t\t\t6,01%")
                
                case "2":
                    print("-VOCÊ ESCOLHEU NÃO VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO")
                    print()
                    
                case _:
                    print("opção inválida")

                
                    
                    

            print(f"VOCÊ ESCOLHEU A QUINA DE NUMERO {Contador_Quantidade_QUINA}")
            print()
            Valor_aposta_quina=input(">>>DIGITE QUANTO CUSTA A APOSTA:")
            while not Valor_aposta_quina.replace(".","",1).isdigit():
                print("digite o valor na forma de dinheiro")
                Valor_aposta_quina=input(">>>DIGITE QUANTO CUSTA A APOSTA:")
            
            Valor_aposta_quina=float(Valor_aposta_quina)

            Numero_apostas_quina=input(">>>DIGITE QUANTAS APOSTAS FORAM FEITAS:")
            while not Numero_apostas_quina.isdigit():
                print("digite um valor inteiro positivo")
                Numero_apostas_quina=input(">>>DIGITE QUANTAS APOSTAS FORAM FEITAS:")

            Numero_apostas_quina=int(Numero_apostas_quina)

            Ganhadores_quina_quina=input(">>>DIGITE QUANTOS GANHARAM A QUINA (5 ACERTOS):")
            while not Ganhadores_quina_quina.isdigit():
                print("digite um valor inteiro positivo")
                Ganhadores_quina_quina=input(">>>DIGITE QUANTOS GANHARAM A QUINA (5 ACERTOS):")

            Ganhadores_quina_quina=int(Ganhadores_quina_quina)

            Ganhadores_quadra_quina=input(">>>DIGITE QUANTOS GANHARAM A QUADRA (4 ACERTOS):")
            while not Ganhadores_quadra_quina.isdigit():
                print("digite um valor inteiro positivo")
                Ganhadores_quadra_quina=input(">>>DIGITE QUANTOS GANHARAM A QUADRA (4 ACERTOS):")
            
            Ganhadores_quadra_quina=int(Ganhadores_quadra_quina)

            Ganhadores_terno=input(">>>DIGITE QUANTOS GANHARAM O TERNO (3 ACERTOS):")
            while not Ganhadores_terno.isdigit():
                print("digite um valor inteiro positivo")
                Ganhadores_terno=input(">>>DIGITE QUANTOS GANHARAM O TERNO (3 ACERTOS):")

            Ganhadores_terno=int(Ganhadores_terno)
        
            #Variáveis QUINA
            Valor_Premio_total_quina = Numero_apostas_quina * Valor_aposta_quina
            Valor_Premio_Bruto_quina = Valor_Premio_total_quina * 0.50 + Acumulador_Valor_quina_quina + Acumulador_Valor_quadra_quina + Acumulador_Valor_Terno + Acumulador_para_próximo_concurso
            #condicionais concursos finalizados em  5
            if Contador_Quantidade_QUINA % 10 == 5:
                Valor_Premio_Bruto_quina +=Acumulador_para_concursos_concursos_finais_5
                Acumulador_para_concursos_concursos_finais_5=0

            Valor_Quina_quina = Valor_Premio_Bruto_quina * 0.35
            Valor_Quadra_quina = Valor_Premio_Bruto_quina * 0.15
            Valor_terno = Valor_Premio_Bruto_quina * 0.10
            Valor_para_concursos_finais_5 = Valor_Premio_Bruto_quina * 0.15
            Valor_Quina_SJ = Valor_Premio_Bruto_quina * 0.15
            Acumulador_para_concursos_concursos_finais_5 += Valor_para_concursos_finais_5
            Numero_total_ganhadores_quina = Ganhadores_quadra_quina+Ganhadores_quina_quina+Ganhadores_terno
            Contador_Quantidade_QUINA += 1
            Quina_SJ += Valor_Quina_SJ
            Valor_para_proximo_concurso=Valor_Premio_Bruto_quina*0.10
            Acumulador_para_próximo_concurso+=Valor_para_proximo_concurso


            #Variávei estatisticas individuais quina
                        
            Valor_Médio_premios_quina=(Valor_Quina_quina+Valor_Quadra_quina+Valor_terno)/(Ganhadores_quina_quina+Ganhadores_quadra_quina+Ganhadores_terno) 
            Seguridade_social_quina=Valor_Premio_total_quina*0.1732
            Fundo_Nacional_cultura_quina=Valor_Premio_total_quina*0.03
            comite_olimpico_quina=Valor_Premio_total_quina*0.017
            fundo_penitenciario_quina=Valor_Premio_total_quina*0.0314
            fundo_nacional_quina=Valor_Premio_total_quina*0.0926
            custos_operacionais_quina=Valor_Premio_total_quina*0.0957
            outros_encargos_quina=Valor_Premio_total_quina*0.0601

          

            #Condicionais para calculo do valor final das faixas de ganhadores
            if Ganhadores_quina_quina > 0:
                Valor_final_quina_quina=Valor_Quina_quina / Ganhadores_quina_quina
            else:
                Valor_final_quina_quina = 0

            if Ganhadores_quadra_quina > 0:
                Valor_final_quadra_quina = Valor_Quadra_quina / Ganhadores_quadra_quina
            else:
                Valor_final_quina_quina = 0
            if Ganhadores_terno > 0:
                 Valor_final_terno = Valor_terno / Ganhadores_terno
            else:
                Valor_final_terno = 0

           #condicionais quina
            if Numero_total_ganhadores_quina > Numero_apostas_quina:
                print("ERRO NO PROGRAMA,O NÚMERO DE GANHADORES NÃO PODE SER MAIOR QUE O NÚMERO DE APOSTAS")
            elif Ganhadores_quina_quina > Numero_apostas_quina:
                print("Número de ganhadores da quina é inválido,pois o número de ganhadores não pode ser maior que o numero de apostas")
            elif Ganhadores_quina_quina > 0:
                print(f"Cada ganhador da quina recebe {Valor_final_quina_quina:.2f} reais")
            elif Ganhadores_quina_quina == 0:
                print("como não houveram ganhadores da quina,o premio foi acumulado para o premio bruto da próxima mega-sena")
                Acumulador_Valor_quina_quina += Valor_Quina_quina
            else:
                print("Numero de ganhadores invalido!,digite um numero maior ou igual a zero")

            #condicionais quadra
            if Numero_total_ganhadores_quina > Numero_apostas_quina:
                print("ERRO NO PROGRAMA,O NÚMERO DE GANHADORES NÃO PODE SER MAIOR QUE O NÚMERO DE APOSTAS")
            elif Ganhadores_quadra_quina > Numero_apostas_quina:
                print("Número de ganhadores da quadra é inválido,pois o número de ganhadores não pode ser maior que o número de apostas")
            elif Ganhadores_quadra_quina > 0:
                print(f"Cada ganhador da quina recebe {Valor_final_quadra_quina:.2f} reais")
            elif Ganhadores_quina_quina == 0:
                print("como não houveram ganhadores da quina,o premio foi acumulado para o premio bruto da próxima mega-sena")
                Acumulador_Valor_quadra_quina += Valor_Quadra_quina
            else:
                print("Numero de ganhadores invalido!,digite um numero maior ou igual a zero.")

            #condicionais terno
            if Numero_total_ganhadores_quina>Numero_apostas_quina:
                print("ERRO NO PROGRAMA,O NÚMERO DE GANHADORES NÃO PODE SER MAIOR QUE O NÚMERO DE APOSTAS")
            elif Ganhadores_terno > Numero_apostas_quina:
                print("Número de ganhadores da quadra é inválido,pois o número de ganhadores não pode ser maior que o número de apostas")
            elif Ganhadores_terno > 0:
                print(f"Cada ganhador da quadra recebe {Valor_final_terno:.2f} reais")
                print()
            elif Ganhadores_terno == 0:
                print("como não houveram ganhadores da quadra,o premio foi acumulado para o premio bruto da próxima mega-sena")
                Acumulador_Valor_Terno += Valor_terno
            else:
                print("Numero de ganhadores invalido!,digite um numero maior ou igual a zero.")

            #condicionais sub-menu para solicitar calculo do valor dos premios
            if Numero_total_ganhadores_quina <= Numero_apostas_quina:
                print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                print("1 - SIM")
                print("2 - NÃO")
                sub_solicitar_calculo_quina=input("")
                while sub_solicitar_calculo_quina != "1" and sub_solicitar_calculo_quina!="2":
                    print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                    print("1 - SIM")
                    print("2 - NÃO")
                    print("digite apenas 1 ou 2")
                    sub_solicitar_calculo_quina=input("")


                match sub_solicitar_calculo_quina:
                    case "1":
                        print(f"calculo para Quina:{Valor_Premio_Bruto_quina}*0.35/{Ganhadores_quina_quina}={Valor_final_quina_quina:.2f}")
                        print(f"calculo para Quadra:{Valor_Premio_Bruto_quina}*0.15/{Ganhadores_quadra_quina}={Valor_final_quadra_quina:.2f}")
                        print(f"calculo para Terno:{Valor_Premio_Bruto_quina}*0.10/{Ganhadores_terno}={Valor_final_terno:.2f}")
                        print()
                    case"2":
                        print("você escolheu não solicitar o calculo dos prêmios")
                    case _ :
                        print("opção inválida")
                print()
                print("VOCÊ DESEJA VISUALIZAR AS ESTATÍSTICAS INDIVIDUAIS")
                print("1 - SIM")
                print("2 - NÃO")
                sub_estatísticas_individuais_quina=input("")
                while sub_estatísticas_individuais_quina != "1" and sub_estatísticas_individuais_quina != "2":
                    print("VOCÊ DESEJA VISUALIZAR AS ESTATÍSTICAS INDIVIDUAIS")
                    print("1 - SIM")
                    print("2 - NÃO")
                    print("digite apenas 1 ou 2")
                    sub_estatísticas_individuais_quina=input("")

                match sub_estatísticas_individuais_quina:
                    case "1":
                        print("VOCÊ ESCOLHEU VISUALIZAR ESTATÍSTICAS INDIVIDUAIS") 
                        print()
                        print("ESTATÍSTICAS INDIVIDUAIS QUINA")
                        print(f"VALOR TOTAL ARRECADADO={Valor_Premio_total_quina:.2f}")
                        print(f"VALOR MÉDIO DOS PRÊMIOS={Valor_Médio_premios_quina:.2f}")
                        print(f"PREMIO BRUTO TOTAL={Valor_Premio_Bruto_quina:.2f}")
                        print(f"SENA={Valor_Quina_quina:.2f}")
                        print(f"QUINA={Valor_Quadra_quina:.2f}")
                        print(f"QUADRA={Valor_terno:.2f}")
                        print(f"ACUMULO PARA PRÓXIMO CONCURSO {Valor_para_concursos_finais_5}")
                        print(f"ACUMULA PARA CONCURSOS FINAS 0 OU 5={Valor_para_concursos_finais_5:.2f}")
                        print(f"QUINA DE SÃO JOÃO={Valor_Quina_SJ:.2f}")
                        print(f"SEGURIDADE SOCIAL={Seguridade_social_quina:.2f}")
                        print(f"FUNDO NACIONAL DE CULTURA={Fundo_Nacional_cultura_quina:.2f}")
                        print(f"COMITÊ OLIMPICO E PARALÍMPICO={comite_olimpico_quina:.2f}")
                        print(f"FUNDO PENITENCIÁRIO NACIONAL={fundo_penitenciario_quina:.2f}")
                        print(f"FUNDO NACIONAL DE SEGURANÇA PÚBLICA={fundo_nacional_quina:.2f}")
                        print(f"CUSTOS OPERACIONAIS={custos_operacionais_quina:.2f}")
                        print(f"OUTROS ENCARGOS E TAXAS LEGAIS={outros_encargos_quina:.2f}")
                    case"2":
                        print("você escolheu não viualizar as estatisticas individuais")
                    case _ :
                        print("opção inválida")



       
        case "3":
            print("VOCÊ ESCOLHEU LOTOfÁCIL")
            print("VOCÊ DESEJA VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO DA LOTOFÁCIL?")
            print("1 - SIM")
            print("2 - NÃO")
            sub_criterios_distribuição_lotofácil=input("")
            while sub_criterios_distribuição_lotofácil !="1" and sub_criterios_distribuição_lotofácil!="2":
                print("VOCÊ ESCOLHEU LOTOfÁCIL")
                print("VOCÊ DESEJA VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO DA LOTOFÁCIL?")
                print("1 - SIM")
                print("2 - NÃO")
                print("digite apenas 1 ou 2")
                sub_criterios_distribuição_lotofácil=input("")
               

            
            match sub_criterios_distribuição_lotofácil:
                case "1":
                    print("VOCÊ ESCOLHEU VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO DA LOTOFÁCIL")
                    print()
                    print("    DESTINAÇÃO:\t\t\t\t\tPERCENTUAL SOBRE A ARRECADAÇÃO TOTAL:")
                    print("-PRÊMIO BRUTO TOTAL\t\t\t\t\t\t43,35%")
                    print("-PREMIOS PRINCIPAIS\t\t\t\t\t62% DO PRÊMIO BRUTO")
                    print("-LOTOFÁCIL DA INDEPENDENCIA\t\t\t\t19% DO PREMIO BRUTO")
                    print("-ACUMULO FINAL 0\t\t\t\t\t10% DO PRÊMIO BRUTO")
                    print("-PREMIAÇÃO FIXA\t\t\t\t\t\t15% DO PRÊMIO BRUTO")
                    print("-SEGURIDADE SOCIAL\t\t\t\t\t17,32% DO PRÊMIO BRUTO")
                    print("-FUNDO NACIONAL  DE CULTURA\t\t\t\t\t3%")
                    print("-COMITÊ OLÍMPICO\t\t\t\t\t\t1,7%")
                    print("-FUNDO PENITENCIÁRIO NACIONAL\t\t\t\t\t3,14%")
                    print("-FUNDO NACIONAL DE SEGURANÇA PÚBLICA\t\t\t\t9,26%")
                    print("-CUSTOS OPERACIONAIS\t\t\t\t\t\t9,57%")
                    print("-OUTROS ENCARGOS E TAXAS LEGAIS\t\t\t\t\t12,66%")
                    print()
                
                case "2":
                    print("-VOCÊ ESCOLHEU NÃO VISUALIZAR OS CRITÉRIOS DE DISTRIBUIÇÃO")
                    print()
                    
                case _:
                    print("opção inválida")

                
                    
                    

            print(f"VOCÊ ESCOLHEU A LOTOFÁCIL DE NUMERO {contador_quantidade_lotofacil}")
            print()
            Valor_aposta_lotofacil=input(">>>DIGITE QUANTO CUSTA A APOSTA:")
            while not Valor_aposta_lotofacil.replace(".","",1).isdigit():
                print("digite o valor da aposta na forma de dinheiro")
                Valor_aposta_lotofacil=input(">>>DIGITE QUANTO CUSTA A APOSTA:")
            
            Valor_aposta_lotofacil=float(Valor_aposta_lotofacil)

            Numero_apostas_lotofacil=input(">>>DIGITE QUANTAS APOSTAS FORAM FEITAS:")
            while not Numero_apostas_lotofacil.isdigit():
                print("digite um valor inteiro positivo")
                Numero_apostas_lotofacil=input(">>>DIGITE QUANTAS APOSTAS FORAM FEITAS:")
            
            Numero_apostas_lotofacil=int(Numero_apostas_lotofacil)

            Ganhadores_premio_principal=input(">>>DIGITE QUANTOS GANHARAM OS PRÊMIOS PRINCIPAIS (15 e 14 ACERTOS):")
            while not Ganhadores_premio_principal.isdigit():
                print("digite um valor inteiro positivo")
                Ganhadores_premio_principal=input(">>>DIGITE QUANTOS GANHARAM OS PRÊMIOS PRINCIPAIS (15 e 14 ACERTOS):")
            
            Ganhadores_premio_principal=int(Ganhadores_premio_principal)

            Ganhadores_premiação_fixa=input(">>>DIGITE QUANTOS GANHARAM A PREMIAÇÃO FIXA (11,12,13 ACERTOS):")
            while not Ganhadores_premiação_fixa.isdigit():
                print("digite um valor inteiro positivo")
                Ganhadores_premiação_fixa=input(">>>DIGITE QUANTOS GANHARAM A PREMIAÇÃO FIXA (11,12,13 ACERTOS):")

            Ganhadores_premiação_fixa=int(Ganhadores_premiação_fixa)
        
            #Variáveis lotofácil
            Valor_Premio_total_lotofacil=Numero_apostas_lotofacil * Valor_aposta_lotofacil
            Valor_Premio_Bruto_lotofacil= Valor_Premio_total_lotofacil * 0.4335+ Acumulador_premios_principais+ Acumulador_premiação_fixa
            #condicionais concursos finalizados em 0 
            if contador_quantidade_lotofacil % 10 == 0:
                Valor_premios_principais += Acumulador_para_concursos_concursos_finais_0
                Acumulador_para_concursos_concursos_finais_0 = 0

            Valor_premios_principais=Valor_Premio_Bruto_lotofacil * 0.62
            Valor_premiação_fixa=Valor_Premio_Bruto_lotofacil * 0.15
            Valor_para_concursos_finais_0=Valor_Premio_Bruto_lotofacil * 0.10
            Valor_lotofacil_da_indpendencia=Valor_Premio_Bruto_lotofacil * 0.13
            Acumulador_para_concursos_concursos_finais_0 += Valor_para_concursos_finais_0
            numero_total_ganhadores_lotofacil=Ganhadores_premiação_fixa+Ganhadores_premio_principal
            contador_quantidade_lotofacil += 1
            Acumulador_Lotofacil_indepedencia+=Valor_lotofacil_da_indpendencia

             
            #Variávei estatisticas individuais
            
            Valor_Médio_premios_lotofácil=(Valor_premios_principais+Valor_premiação_fixa)/(Ganhadores_premio_principal+Ganhadores_premiação_fixa) 
            Seguridade_social_lotofácil=Valor_Premio_total_lotofacil*0.1732
            Fundo_Nacional_cultura_lotofacil=Valor_Premio_total_lotofacil*0.03
            comite_olimpico_lotofacil=Valor_Premio_total_lotofacil*0.017
            fundo_penitenciario_lotofacil=Valor_Premio_total_lotofacil*0.0314
            fundo_nacional_lotofacil=Valor_Premio_total_lotofacil*0.0926
            custos_operacionais_lotofacil=Valor_Premio_total_lotofacil*0.0957
            outros_encargos_lotofacil=Valor_Premio_total_lotofacil*0.1266

             

            #condicionais concursos finalizados em 0 
            if Contador_Quantidade_Mega_Sena % 10 == 0:
                Valor_premios_principais=Valor_Premio_Bruto_lotofacil * 0.62 + Acumulador_para_concursos_concursos_finais_0

            #Condicionais para calculo do valor final das faixas de ganhadores
            if Ganhadores_premio_principal > 0:
                Valor_final_premios_principais=Valor_premios_principais / Ganhadores_premio_principal
            else:
                Valor_fina_premios_principais = 0
            if Ganhadores_premiação_fixa > 0:
                Valor_final_premiação_fixa = Valor_premiação_fixa / Ganhadores_premiação_fixa
            else:
                Valor_final_premiação_fixa = 0
            
            #condicionais premio principal
            if numero_total_ganhadores_lotofacil>Numero_apostas_lotofacil:
                print("ERRO NO PROGRAMA,O NÚMERO DE GANHADORES NÃO PODE SER MAIOR QUE O NÚMERO DE APOSTAS")
            elif Ganhadores_premio_principal > Numero_apostas_lotofacil:
                print("Número de ganhadores do premio principal é inválido,pois o número de ganhadores não pode ser maior que o numero de apostas")
            elif Ganhadores_premio_principal > 0:
                print(f"Cada ganhador do premio principal recebe {Valor_final_premios_principais:.2f} reais")
            elif Ganhadores_premio_principal == 0:
                print("como não houveram ganhadores do premio principal,o premio foi acumulado para o premio bruto da próxima lotofacil")
                Acumulador_premios_principais += Valor_premios_principais
            else:
                print("Numero de ganhadores invalido!,digite um numero maior ou igual a zero")

            #condicionais premiação fixa
            if numero_total_ganhadores_lotofacil>Numero_apostas_lotofacil:
                print("ERRO NO PROGRAMA,O NÚMERO DE GANHADORES NÃO PODE SER MAIOR QUE O NÚMERO DE APOSTAS")
            elif Ganhadores_premiação_fixa > Numero_apostas_lotofacil:
                print("Número de ganhadores da premição fixa é inválido,pois o número de ganhadores não pode ser maior que o número de apostas")
            elif Ganhadores_premiação_fixa > 0:
                print(f"Cada ganhador da premiação fixa recebe {Valor_final_premiação_fixa:.2f} reais")
            elif Ganhadores_premiação_fixa == 0:
                print("como não houveram ganhadores da premiação fixa,o premio foi acumulado para o premio bruto da próxima lotofácil")
                Acumulador_premiação_fixa += Valor_premiação_fixa
            else:
                print("Numero de ganhadores invalido!,digite um numero maior ou igual a zero.")


            #condicionais sub-menu para solicitar calculo do valor dos premios
            if numero_total_ganhadores_lotofacil <= Numero_apostas_lotofacil:
                print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                print("1 - SIM")
                print("2 - NÃO")
                sub_solicita_calculo_lotofacil=input("")
                while sub_solicita_calculo_lotofacil != "1" and sub_solicita_calculo_lotofacil !="2":
                    print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                    print("1 - SIM")
                    print("2 - NÃO")
                    print("digite apenas 1 ou 2")
                    sub_solicita_calculo_lotofacil=input("")

                match sub_solicita_calculo_lotofacil:
                    case "1":
                        print(f"calculo para Prêmios principais:{Valor_Premio_Bruto_lotofacil}*0.62/{Ganhadores_premio_principal}={Valor_final_premios_principais:.2f}")
                        print(f"calculo para Prêmiação fixa:{Valor_Premio_Bruto_lotofacil}*0.15/{Ganhadores_premiação_fixa}={Valor_final_premiação_fixa:.2f}")
                       
                        print()
                    case"2":
                        print("você escolheu não solicitar o calculo dos prêmios")
                        print()
                    case _ :
                        print("opção inválida")

                print()
                print("VOCÊ DESEJA VISUALIZAR AS ESTATÍSTICAS INDIVIDUAIS")
                print("1 - SIM")
                print("2 - NÃO")
                sub_solicitar_estatísticas_individuais_lotofacil=input("")
                while  sub_solicitar_estatísticas_individuais_lotofacil != "1" and  sub_solicitar_estatísticas_individuais_lotofacil !="2":
                    print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                    print("1 - SIM")
                    print("2 - NÃO")
                    print("digite apenas 1 ou 2")
                    sub_solicitar_estatísticas_individuais_lotofacil=input("")

                match sub_solicitar_estatísticas_individuais_lotofacil:
                    case "1":
                        print("VOCÊ ESCOLHEU VISUALIZAR ESTATÍSTICAS INDIVIDUAIS") 
                        print()
                        print("ESTATÍSTICAS INDIVIDUAIS LOTOFÁCIL")
                        print(f"VALOR TOTAL ARRECADADO={Valor_Premio_total_lotofacil:.2f}")
                        print(f"VALOR MÉDIO DOS PRÊMIOS={Valor_Médio_premios_lotofácil:.2f}")
                        print(f"PREMIO BRUTO TOTAL={Valor_Premio_Bruto_lotofacil:.2f}")
                        print(f"PREMIOS PINCIPAIS={Valor_premios_principais:.2f}")
                        print(f"PREMIAÇÃO FIXA={Valor_premiação_fixa:.2f}")
                        print(f"ACUMULA PARA CONCURSOS FINAS 0={Valor_para_concursos_finais_0:.2f}")
                        print(f"QUINA DE LOTOFÁCIL DA INDEPENDÊNCIA={Valor_lotofacil_da_indpendencia:.2f}")
                        print(f"SEGURIDADE SOCIAL={Seguridade_social_lotofácil:.2f}")
                        print(f"FUNDO NACIONAL DE CULTURA={Fundo_Nacional_cultura_lotofacil:.2f}")
                        print(f"COMITÊ OLIMPICO E PARALÍMPICO={comite_olimpico_lotofacil:.2f}")
                        print(f"FUNDO PENITENCIÁRIO NACIONAL={fundo_penitenciario_lotofacil:.2f}")
                        print(f"FUNDO NACIONAL DE SEGURANÇA PÚBLICA={fundo_nacional_lotofacil:.2f}")
                        print(f"CUSTOS OPERACIONAIS={custos_operacionais_lotofacil:.2f}")
                        print(f"OUTROS ENCARGOS E TAXAS LEGAIS={outros_encargos_lotofacil:.2f}")
                    case"2":
                        print("você escolheu não solicitar o calculo dos prêmios")
                        print()
                    case _ :
                        print("opção inválida")


        
        
       
        case "4":
                print("SELCIONE QUAL CASO ESPECIAL VOCÊ QUE JOGAR")  
                print("1 - MEGA DA VIRADA")  
                print("2 - QUINA DE SÃO JOÃO")
                print("3 - LOTAFÁCIL DA INDEPENDÊNCIA")
                sub_casos_especiais=input("")
                while sub_casos_especiais!="1" and sub_casos_especiais!="2" and sub_casos_especiais!="3":
                    print("SELCIONE QUAL CASO ESPECIAL VOCÊ QUE JOGAR")  
                    print("1 - MEGA DA VIRADA")  
                    print("2 - QUINA DE SÃO JOÃO")
                    print("3 - LOTAFÁCIL DA INDEPENDÊNCIA")
                    print("digite apenas 1,2 ou 3")
                    sub_casos_especiais=input("")

                match sub_casos_especiais:
                    case "1":
                        print("VOCÊ ESCOLHEU A MEGA DA VIRADA")
                        print()
                        Ganhadores_sena_Mega_virada=input("Digite o numero de ganhadores da sena:")
                        while not Ganhadores_sena_Mega_virada.isdigit():
                            print("digite um valor inteiro positivo")
                            Ganhadores_sena_Mega_virada=input("Digite o numero de ganhadores da sena:")
                        
                        Ganhadores_sena_Mega_virada=int(Ganhadores_sena_Mega_virada)

                        Ganhadores_quina_M_v=input("Digite o numero de ganhadores da quina:")
                        while not Ganhadores_quina_M_v.isdigit():
                            print("digite um valor inteiro positivo")
                            Ganhadores_quina_M_v=input("Digite o numero de ganhadores da quina:")

                        Ganhadores_quina_M_v=int(Ganhadores_sena_Mega_virada)

                        Ganhadores_quadra_M_v=input("Digite o numero de ganhadores da quadra:")
                        while not Ganhadores_quadra_M_v.isdigit():
                            print("digite um valor inteiro positivo")
                            Ganhadores_quadra_M_v=input("Digite o numero de ganhadores da quadra:")

                        Ganhadores_quadra_M_v=int(Ganhadores_quadra_M_v)

                        
                        Valor_sena_M_v=Mega_Virada*0.35
                        Valor_quina_M_v=Mega_Virada*0.19
                        Valor_quadra_mega_sena_virada=Mega_Virada*0.19
                        
                        #condicionais Mega Virada
                        #condicionais sena
                        if Ganhadores_sena_Mega_virada > 0:
                            premio_sena_Mega_sena_virada=Valor_sena_M_v/Ganhadores_sena_Mega_virada
                            print(f"Cada ganhador da sena recebeu {premio_sena_Mega_sena_virada:.2f} reais")
                        else:
                            premio_sena_Mega_sena_virada=0
                            print("como não houveram ganhadores da sena o premio foi somado á quina")
                        #condiconais quina 
                        if Ganhadores_quina_M_v > 0 and Ganhadores_sena_Mega_virada == 0 :
                            premio_quina_Mega_sena_virada=(Valor_quina_M_v+Valor_sena_M_v)/Ganhadores_quina_M_v
                            print(f"Cada ganhador da quina recebeu {premio_quina_Mega_sena_virada:.2f} rais ")
                        elif Ganhadores_quina_M_v > 0:
                            premio_quina_Mega_sena_virada=Valor_quina_M_v/Ganhadores_quina_M_v
                            print(f"Cada ganhador da quina recebeu {premio_quina_Mega_sena_virada:.2f} rais ")
                        else:
                            premio_quina_Mega_sena_virada=0
                            print(f"Como não houveram ganhadores o premio da quina foi somado ao premio da quadra")
                        #condicionais quadra
                        if Ganhadores_quadra_M_v > 0 and Ganhadores_sena_Mega_virada == 0 and Ganhadores_quina_M_v == 0 :
                            premio_quadra_Mega_virada=(Valor_quadra_mega_sena_virada+Valor_quina_M_v+Valor_sena_M_v)/Ganhadores_quadra_M_v
                            print(f"Cada ganhador da quadra recebeu {premio_quadra_Mega_virada:.2f}")
                        elif Ganhadores_quadra_M_v > 0 and Ganhadores_sena_Mega_virada > 0 and Ganhadores_quina_M_v == 0:
                             premio_quadra_Mega_virada=(Valor_quadra_mega_sena_virada+Valor_quina_M_v)/Ganhadores_quadra_M_v
                             print(f"Cada ganhador da quadra recebeu {premio_quadra_Mega_virada:.2f}")
                        elif Ganhadores_quadra_M_v > 0:
                            premio_quadra_Mega_virada=Valor_quadra_mega_sena_virada/Ganhadores_quadra_M_v
                            print(f"Cada ganhador da quadra recebeu {premio_quadra_Mega_virada:.2f}")

                        print()
                       
                        print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                        print("1 - SIM")
                        print("2 - NÃO")
                        sub_caulo_premios_mega_virada=input("")
                        while sub_caulo_premios_mega_virada != "1" and sub_caulo_premios_mega_virada != "2":
                            print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                            print("1 - SIM")
                            print("2 - NÃO")
                            print("digite apenas 1 ou 2")
                            sub_caulo_premios_mega_virada=input("")


                        match sub_caulo_premios_mega_virada:
                            case "1":
                                if Ganhadores_sena_Mega_virada > 0:
                                    print(f"calculo para Sena: {premio_sena_Mega_sena_virada}={Valor_sena_M_v}/{Ganhadores_sena_Mega_virada}")
                            
                                else:
                                    premio_sena_Mega_sena_virada=0
                                    print("como não houveram ganhadores da sena o premio foi somado á quina")
                                #condiconais quina 
                                if Ganhadores_quina_M_v > 0 and Ganhadores_sena_Mega_virada == 0 :
                                    print(f"Calculo da Quina:{premio_quina_Mega_sena_virada}=({Valor_quina_M_v}+{Valor_sena_M_v})/{Ganhadores_quina_M_v}")
                            
                                elif Ganhadores_quina_M_v > 0:
                                   print(f"Calculo da Quina: {premio_quina_Mega_sena_virada}={Valor_quina_M_v}/{Ganhadores_quina_M_v}") 
                                   
                                else:
                                    premio_quina_Mega_sena_virada=0
                                    print(f"Como não houveram ganhadores o premio da quina foi somado ao premio da quadra")
                                #condicionais quadra
                                if Ganhadores_quadra_M_v > 0 and Ganhadores_sena_Mega_virada == 0 and Ganhadores_quina_M_v == 0 :
                                    print(f"Calculo Quadra:{premio_quadra_Mega_virada}=({Valor_quadra_mega_sena_virada}+{Valor_quina_M_v+Valor_sena_M_v})/{Ganhadores_quadra_M_v}")
                                    
                                elif Ganhadores_quadra_M_v > 0 and Ganhadores_sena_Mega_virada > 0 and Ganhadores_quina_M_v == 0:
                                    print(f"Calculo Quadra:{premio_quadra_Mega_virada}=({Valor_quadra_mega_sena_virada}+{Valor_quina_M_v})/{Ganhadores_quadra_M_v}")
                            
                                elif Ganhadores_quadra_M_v > 0:
                                    print(f"Calculo Quadra{premio_quadra_Mega_virada}={Valor_quadra_mega_sena_virada}/{Ganhadores_quadra_M_v}")
                            case"2":
                                print("VOCÊ ESCOLHEU NÃO VISUALIZAR O CALCULO DOS PREMIOS")
                            case"_":
                                print("OPÇÃO INVALIDA")
                       
                                   
                                
                                
                               
                    case "2":
                        print("VOCÊ ESCOLHEU A QUINA DE SÃO JOÃO")
                        Ganhadores_quina_Quina_SJ=input("Digite o numero de ganhadores da quina:")
                        while not Ganhadores_quina_Quina_SJ.isdigit():
                            print("digite apenas numeros inteiros positivos")
                            Ganhadores_quina_Quina_SJ=input("Digite o numero de ganhadores da quina:")

                        Ganhadores_quina_Quina_SJ=int(Ganhadores_quina_Quina_SJ)

                        Ganhadores_quadra_Quina_SJ=input("Digite o numero de ganhadores da quadra:")
                        while not Ganhadores_quadra_Quina_SJ.isdigit():
                            print("digite apenas numeros inteiros positivos")
                            Ganhadores_quadra_Quina_SJ=input("Digite o numero de ganhadores da quadra:")
                            
                        Ganhadores_quadra_Quina_SJ=int(Ganhadores_quadra_Quina_SJ)

                        Ganhadores_terno_Quina_SJ=input("Digite o numero de ganhadores do terno:")
                        while not Ganhadores_terno_Quina_SJ.isdigit():
                            print("digite apenas numeros inteiros positivos")
                            Ganhadores_terno_Quina_SJ=input("Digite o numero de ganhadores do terno:")

                        Ganhadores_terno_Quina_SJ=int(Ganhadores_terno_Quina_SJ)
                        
                        Valor_quina_Quina_SJ=Quina_SJ*0.35
                        Valor_quadra_Quina_SJ=Quina_SJ*0.15
                        Valor_terno_Quina_SJ=Quina_SJ*0.10
                        
                        #condicionais QIONA SJ
                        #condicionais quina
                        if Ganhadores_quina_Quina_SJ > 0:
                            premio_quina_Quina_SJ=Valor_quina_Quina_SJ/Ganhadores_quina_Quina_SJ
                            print(f"Cada ganhador da sena recebeu {premio_quina_Quina_SJ:.2f} reais")
                        else:
                            premio_quina_Quina_SJ=0
                            print("como não houveram ganhadores da sena o premio foi somado á quadra")
                        #condiconais quadra 
                        if Ganhadores_quadra_Quina_SJ > 0 and Ganhadores_quina_Quina_SJ == 0 :
                            premio_quadra_Quina_SJ=(Valor_quina_Quina_SJ+Valor_quadra_Quina_SJ)/Ganhadores_quadra_Quina_SJ
                            print(f"Cada ganhador da quina recebeu {premio_quadra_Quina_SJ:.2f} reais ")
                        elif Ganhadores_quina_Quina_SJ > 0:
                            premio_quadra_Quina_SJ=Valor_quadra_Quina_SJ/Ganhadores_quadra_Quina_SJ
                            print(f"Cada ganhador da quina recebeu {premio_quadra_Quina_SJ:.2f} reais ")
                        else:
                            premio_quadra_Quina_SJ=0
                            print(f"Como não houveram ganhadores o premio da quadra foi somado ao premio do terno")
                        #condicionais terno
                        if Ganhadores_terno_Quina_SJ > 0 and Ganhadores_quadra_Quina_SJ == 0 and Ganhadores_quina_Quina_SJ == 0 :
                            premio_terno_Quina_SJ=(Valor_terno_Quina_SJ+Valor_quadra_Quina_SJ+Valor_quina_Quina_SJ)/Ganhadores_terno_Quina_SJ
                            print(f"Cada ganhador da quadra recebeu {premio_terno_Quina_SJ:.2f}")
                        elif Ganhadores_terno_Quina_SJ > 0 and Ganhadores_quina_Quina_SJ > 0 and Ganhadores_quadra_Quina_SJ == 0:
                             premio_terno_Quina_SJ=(Valor_terno_Quina_SJ+Valor_quadra_Quina_SJ)/Ganhadores_terno_Quina_SJ
                             print(f"Cada ganhador da quadra recebeu {premio_terno_Quina_SJ:.2f}")
                        elif Ganhadores_terno_Quina_SJ > 0:
                            premio_terno_Quina_SJ=Valor_terno_Quina_SJ/Ganhadores_terno_Quina_SJ
                            print(f"Cada ganhador da quadra recebeu {premio_terno_Quina_SJ:.2f}")

                        print("")
                        print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                        print("1 - SIM")
                        print("2 - NÃO")
                        sub_calculo_quina_SJ=input("")
                        while sub_calculo_quina_SJ != "1" and sub_calculo_quina_SJ!= "2":
                            print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                            print("1 - SIM")
                            print("2 - NÃO")
                            print("digite apenas 1 ou 2")
                            sub_calculo_quina_SJ=input("")

                        match sub_calculo_quina_SJ:
                            case "1":
                                #condicionais quina
                                if Ganhadores_quina_Quina_SJ > 0:
                                    print(f"calculo Quina{premio_quina_Quina_SJ}={Valor_quina_Quina_SJ}/{Ganhadores_quina_Quina_SJ}")
                                    
                                else:
                                    premio_quina_Quina_SJ=0
                                    print("como não houveram ganhadores da sena o premio foi somado á quadra")
                                #condiconais quadra 
                                if Ganhadores_quadra_Quina_SJ > 0 and Ganhadores_quina_Quina_SJ == 0 :
                                    print(f"calculo Quadra{premio_quadra_Quina_SJ}=({Valor_quina_Quina_SJ}+{Valor_quadra_Quina_SJ})/{Ganhadores_quadra_Quina_SJ}")
                                    
                                elif Ganhadores_quina_Quina_SJ > 0:
                                   print (f"calculo Quadra{premio_quadra_Quina_SJ}={Valor_quadra_Quina_SJ}/{Ganhadores_quadra_Quina_SJ}")
                                   
                                else:
                                    premio_quadra_Quina_SJ=0
                                    print("Como não houveram ganhadores o premio da quadra foi somado ao premio do terno")
                                    #condicionais terno
                                if Ganhadores_terno_Quina_SJ > 0 and Ganhadores_quadra_Quina_SJ == 0 and Ganhadores_quina_Quina_SJ == 0 :
                                    print(f"calculo Terno:{premio_terno_Quina_SJ}=({Valor_terno_Quina_SJ}+{Valor_quadra_Quina_SJ+Valor_quina_Quina_SJ})/{Ganhadores_terno_Quina_SJ}")
                                    
                                elif Ganhadores_terno_Quina_SJ > 0 and Ganhadores_quina_Quina_SJ > 0 and Ganhadores_quadra_Quina_SJ == 0:
                                    print(f"calculo Terno:{premio_terno_Quina_SJ}=({Valor_terno_Quina_SJ}+{Valor_quadra_Quina_SJ})/{Ganhadores_terno_Quina_SJ}")
                                    
                                elif Ganhadores_terno_Quina_SJ > 0:
                                    print(f"calculo Terno:{premio_terno_Quina_SJ}={Valor_terno_Quina_SJ}/{Ganhadores_terno_Quina_SJ}")
                            case"2":
                                print("VOCÊ ESCOLHEU NÃO VISUALIZAR O CALCULO DOS PREMIOS")
                                print()
                            case"_":
                                print("OPÇÃO INVALIDA")   
                                
                        

                    case "3":
                            print("VOCÊ ESCOLHEU A LOTOFÁCIL DA INDEPENDENCIA")
                            Ganhadores_lotofácil_independencia_premios_principais=input("Digite o numero de ganhadores dos premioa principais:")
                            while not  Ganhadores_lotofácil_independencia_premios_principais.isdigit():
                                print("digite apenas numeros inteiros positivos")
                                Ganhadores_lotofácil_independencia_premios_principais=input("Digite o numero de ganhadores dos premioa principais:")

                            Ganhadores_lotofácil_independencia_premios_principais=int(Ganhadores_lotofácil_independencia_premios_principais)
                            
                                
                            Ganhadores_lotofácil_independencia_premiação_fixa=input("Digite o numero de ganhadores da premiação fixa:")
                            while not Ganhadores_lotofácil_independencia_premiação_fixa.isdigit():
                                print("digite apenas numeros inteiros positivos")
                                Ganhadores_lotofácil_independencia_premiação_fixa=input("Digite o numero de ganhadores da premiação fixa:")

                            Ganhadores_lotofácil_independencia_premiação_fixa=int(Ganhadores_lotofácil_independencia_premiação_fixa)
                           
                            Valor_lotofácil_independencia_premios_principais=Acumulador_Lotofacil_indepedencia*0.62
                            Valor_lotofácil_independencia_premiação_fixa=Acumulador_Lotofacil_indepedencia*0.15
                            
                        
                            #condicionais LOTOFÁCIL INDEPENDENCIA
                            #condicionais premios principais
                            if Ganhadores_lotofácil_independencia_premios_principais > 0:
                                premio_lotofácil_independencia_premios_principais=Valor_lotofácil_independencia_premios_principais/Ganhadores_lotofácil_independencia_premios_principais
                                print(f"Cada ganhador dos premios principais recebeu {premio_lotofácil_independencia_premios_principais:.2f} reais")
                            else:
                                premio_lotofácil_independencia_premios_principais=0
                                print("como não houveram ganhadores dos premios principais o premio foi somado á premiação fixa")
                            #condiconais premiação fixa
                            if Ganhadores_lotofácil_independencia_premiação_fixa > 0 and Ganhadores_lotofácil_independencia_premios_principais == 0 :
                                premio_lotofácil_independencia_premiação_fixa=(Valor_lotofácil_independencia_premios_principais+Valor_lotofácil_independencia_premiação_fixa)/Ganhadores_lotofácil_independencia_premiação_fixa
                                print(f"Cada ganhador da premiação fixa recebeu {premio_lotofácil_independencia_premiação_fixa:.2f} reais ")
                            elif Ganhadores_lotofácil_independencia_premiação_fixa > 0:
                                premio_lotofácil_independencia_premiação_fixa=Valor_lotofácil_independencia_premiação_fixa/Ganhadores_lotofácil_independencia_premiação_fixa
                                print(f"Cada ganhador da premiação fixa recebeu {premio_lotofácil_independencia_premiação_fixa:.2f} reais ")

                            

                            print("")
                            print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                            print("1 - SIM")
                            print("2 - NÃO")
                            sub_calculo_lotofacil_independencia= input("")
                            while sub_calculo_lotofacil_independencia !="1" and sub_calculo_lotofacil_independencia!="2":
                                print("VOCÊ DESEJA SOLICITAR O CALCULO DO VALOR DOS PRÊMIOS?")
                                print("1 - SIM")
                                print("2 - NÃO")
                                print("digite apena 1 ou 2")
                            sub_calculo_lotofacil_independencia= input("")

                            match sub_calculo_lotofacil_independencia :
                                case "1":
                                  #condicionais premios principais
                                    if Ganhadores_lotofácil_independencia_premios_principais > 0:
                                       print(f"calculo premios principais:{premio_lotofácil_independencia_premios_principais}={Valor_lotofácil_independencia_premios_principais}/{Ganhadores_lotofácil_independencia_premios_principais}") 

                                    else:
                                        premio_lotofácil_independencia_premios_principais=0
                                    print("como não houveram ganhadores dos premios principais o premio foi somado á premiação fixa")
                                #condiconais premiação fixa
                                    if Ganhadores_lotofácil_independencia_premiação_fixa > 0 and Ganhadores_lotofácil_independencia_premios_principais == 0 :
                                        print(f"calculo premiação fixa:{premio_lotofácil_independencia_premiação_fixa}=({Valor_lotofácil_independencia_premios_principais}+{Valor_lotofácil_independencia_premiação_fixa})/{Ganhadores_lotofácil_independencia_premiação_fixa}")
                                        
                                    elif Ganhadores_lotofácil_independencia_premiação_fixa > 0:
                                        print(f"calculo premiação fixa:{premio_lotofácil_independencia_premiação_fixa}={Valor_lotofácil_independencia_premiação_fixa}/{Ganhadores_lotofácil_independencia_premiação_fixa}")
                                        
                                case"2":
                                    print("VOCÊ ESCOLHEU NÃO VISUALIZAR O CALCULO DOS PREMIOS")
                                    print()
                                case"_":
                                    print("OPÇÃO INVALIDA")   
                                
        case"5":
            print()
            print("VOCÊ ESCOLHEU VISUALIZAR AS ESTATÍSTICAS GERIAS") 
            print()
            #condicionais rentabilidade jogador
            if Valor_Médio_premios_Mega_sena>Valor_Médio_premios_lotofácil and Valor_Médio_premios_Mega_sena>Valor_Médio_premios_quina:
                print("A LOTERIA MAIS RENTÁVEL PARA O JOGADOR É A MEGA-SENA")
                print(f"VALOR MÉDIO DO PÊMIO DA MEGA-SENA={Valor_Médio_premios_Mega_sena:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA QUINA={Valor_Médio_premios_quina:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA LOTOFÁCIL={Valor_Médio_premios_lotofácil:.2f}")
                print()
            elif Valor_Médio_premios_quina>Valor_Médio_premios_lotofácil and Valor_Médio_premios_quina>Valor_Médio_premios_Mega_sena:
                print("A LOTERIA MAIS RENTÁVEL PARA O JOGADOR É A QUINA")
                print(f"VALOR MÉDIO DO PÊMIO DA MEGA-SENA={Valor_Médio_premios_Mega_sena:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA QUINA={Valor_Médio_premios_quina:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA LOTOFÁCIL={Valor_Médio_premios_lotofácil:.2f}")
                print()
            elif Valor_Médio_premios_lotofácil>Valor_Médio_premios_Mega_sena and Valor_Médio_premios_lotofácil>Valor_Médio_premios_quina:
                print("A LOTERIA MAIS RENTÁVEL PARA O JOGADOR É A LOTOFÁCIL")
                print(f"VALOR MÉDIO DO PÊMIO DA MEGA-SENA={Valor_Médio_premios_Mega_sena:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA QUINA={Valor_Médio_premios_quina:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA LOTOFÁCIL={Valor_Médio_premios_lotofácil:.2f}")
                print()

            elif  Valor_Médio_premios_lotofácil == Valor_Médio_premios_Mega_sena and Valor_Médio_premios_lotofácil == Valor_Médio_premios_quina:
                print("A RENTABILIDADE DAS LOTERIAS É IGUAL")
                print(f"VALOR MÉDIO DO PÊMIO DA MEGA-SENA={Valor_Médio_premios_Mega_sena:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA QUINA={Valor_Médio_premios_quina:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA LOTOFÁCIL={Valor_Médio_premios_lotofácil:.2f}")
                print()
            
            elif  Valor_Médio_premios_lotofácil == Valor_Médio_premios_Mega_sena and Valor_Médio_premios_lotofácil> Valor_Médio_premios_quina:
                print("AS LOTERIAS MAIS RENTÁVEIS PARA O JOGADOR SÃO A LOTOFÁCIL E A MEGA-SENA")
                print(f"VALOR MÉDIO DO PÊMIO DA MEGA-SENA={Valor_Médio_premios_Mega_sena:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA QUINA={Valor_Médio_premios_quina:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA LOTOFÁCIL={Valor_Médio_premios_lotofácil:.2f}")
                print()

            elif  Valor_Médio_premios_lotofácil == Valor_Médio_premios_quina and Valor_Médio_premios_lotofácil> Valor_Médio_premios_Mega_sena:
                print("AS LOTERIAS MAIS RENTÁVEIS PARA O JOGADOR SÃO A LOTOFÁCIL E A QUINA")
                print(f"VALOR MÉDIO DO PÊMIO DA MEGA-SENA={Valor_Médio_premios_Mega_sena:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA QUINA={Valor_Médio_premios_quina:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA LOTOFÁCIL={Valor_Médio_premios_lotofácil:.2f}")
                print()
            
            elif  Valor_Médio_premios_quina == Valor_Médio_premios_Mega_sena and Valor_Médio_premios_quina> Valor_Médio_premios_lotofácil:
                print("AS LOTERIAS MAIS RENTÁVEIS PARA O JOGADOR SÃO A QUINA E A MEGA-SENA")
                print(f"VALOR MÉDIO DO PÊMIO DA MEGA-SENA={Valor_Médio_premios_Mega_sena:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA QUINA={Valor_Médio_premios_quina:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA LOTOFÁCIL={Valor_Médio_premios_lotofácil:.2f}")
                print()

            elif Valor_Médio_premios_quina == 0 and Valor_Médio_premios_lotofácil == 0 and Valor_Médio_premios_Mega_sena == 0:
                print("NÃO TEM COMO MEDIR A RENTABILIDADE DOS PREMIO POIS NÃO HOUVE PREMIOS")
                print(f"VALOR MÉDIO DO PÊMIO DA MEGA-SENA={Valor_Médio_premios_Mega_sena:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA QUINA={Valor_Médio_premios_quina:.2f}")
                print(f"VALOR MÉDIO DO PRÊMIO DA LOTOFÁCIL={Valor_Médio_premios_lotofácil:.2f}")
                print()

            
            
            #condicionais rentabilidade fundos

            #SEGURIDADE SOCIAL
            if Seguridade_social>Seguridade_social_quina and Seguridade_social>Seguridade_social_lotofácil:
                print("A LOTERIA MAIS RENTÁVEL PARA A  SEGURIDADE SOCIAL É A MEGA-SENA")
                print(f"VALOR DA SEGURIDADE SOCIAL DA MEGA-SENA={Seguridade_social:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA QUINA={Seguridade_social_quina:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA LOTOFÁCIL={Seguridade_social_lotofácil:.2f}")
                print()

            elif Seguridade_social_quina>Seguridade_social and Seguridade_social_quina>Seguridade_social_lotofácil:
                print("A LOTERIA MAIS RENTÁVEL PARA A SEGURIDADE SOCIAL É A QUINA")
                print(f"VALOR DA SEGURIDADE SOCIAL DA MEGA-SENA={Seguridade_social:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA QUINA={Seguridade_social_quina:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA LOTOFÁCIL={Seguridade_social_lotofácil:.2f}")
                print()

            elif Seguridade_social_lotofácil>Seguridade_social_quina and Seguridade_social_lotofácil>Seguridade_social:
                print("A LOTERIA MAIS RENTÁVEL PARA A  SEGURIDADE SOCIAL É A LOTOFÁCIL")
                print(f"VALOR DA SEGURIDADE SOCIAL DA MEGA-SENA={Seguridade_social:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA QUINA={Seguridade_social_quina:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA LOTOFÁCIL={Seguridade_social_lotofácil:.2f}")
                print()

            elif Seguridade_social == Seguridade_social_quina and Seguridade_social>Seguridade_social_lotofácil:
                print("AS LOTERIAS MAIS RENTÁVEIS PARA A  SEGURIDADE SOCIAL SÃO A MEGA-SENA E A QUINA")
                print(f"VALOR DA SEGURIDADE SOCIAL DA MEGA-SENA={Seguridade_social:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA QUINA={Seguridade_social_quina:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA LOTOFÁCIL={Seguridade_social_lotofácil:.2f}")
                print()
            
            elif Seguridade_social == Seguridade_social_lotofácil and Seguridade_social>Seguridade_social_quina:
                print("AS LOTERIAS MAIS RENTÁVEIS PARA A  SEGURIDADE SOCIAL SÃO A MEGA-SENA E A LOTOFÁCIL")
                print(f"VALOR DA SEGURIDADE SOCIAL DA MEGA-SENA={Seguridade_social:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA QUINA={Seguridade_social_quina:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA LOTOFÁCIL={Seguridade_social_lotofácil:.2f}")
                print()
            
            elif Seguridade_social_quina == Seguridade_social_lotofácil and Seguridade_social_quina>Seguridade_social:
                print("AS LOTERIAS MAIS RENTÁVEIS PARA A  SEGURIDADE SOCIAL SÃO A QUINA E A LOTOFÁCIL")
                print(f"VALOR DA SEGURIDADE SOCIAL DA MEGA-SENA={Seguridade_social:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA QUINA={Seguridade_social_quina:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA LOTOFÁCIL={Seguridade_social_lotofácil:.2f}")
                print()

            elif Seguridade_social_lotofácil == 0 and Seguridade_social_quina == 0 and Seguridade_social == 0:
                print("NÃO TEM COMO MEDIR A RENTABILIDADE DOS FUNDOS")
                print(f"VALOR DA SEGURIDADE SOCIAL DA MEGA-SENA={Seguridade_social:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA QUINA={Seguridade_social_quina:.2f}")
                print(f"VALOR DA  SEGURIDADE SOCIAL DA LOTOFÁCIL={Seguridade_social_lotofácil:.2f}")
                print()
            

            #FUNDO NACIONAL DE CULTURA
            if Fundo_Nacional_cultura>Fundo_Nacional_cultura_quina and Fundo_Nacional_cultura>Fundo_Nacional_cultura_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA O FUNDO NACIONAL É A MEGA-SENA")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURAL DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()
            elif Fundo_Nacional_cultura_quina > Fundo_Nacional_cultura and Fundo_Nacional_cultura_quina > Fundo_Nacional_cultura_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA A SEGURIDADE SOCIAL É A QUINA")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURAL DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()
            elif Fundo_Nacional_cultura_lotofacil> Fundo_Nacional_cultura_quina and Fundo_Nacional_cultura_lotofacil>Fundo_Nacional_cultura:
                print("A LOTERIA MAIS RENTÁVEL PARA A  SEGURIDADE SOCIAL É A LOTOFÁCIL")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURAL DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()
            elif Fundo_Nacional_cultura==Fundo_Nacional_cultura_quina and Fundo_Nacional_cultura>Fundo_Nacional_cultura_lotofacil:
                print("A LOTERIAS MAIS RENTÁVEIS PARA O FUNDO NACIONAL SÃO A MEGA-SENA E A QUINA")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURAL DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()
            
            elif Fundo_Nacional_cultura==Fundo_Nacional_cultura_lotofacil and Fundo_Nacional_cultura>Fundo_Nacional_cultura_quina:
                print("A LOTERIAS MAIS RENTÁVEIS PARA O FUNDO NACIONAL SÃO A MEGA-SENA E A LOTOFÁCIL")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURAL DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()
            
            elif Fundo_Nacional_cultura_lotofacil==Fundo_Nacional_cultura_quina and Fundo_Nacional_cultura_lotofacil>Fundo_Nacional_cultura:
                print("A LOTERIAS MAIS RENTÁVEIS PARA O FUNDO NACIONAL SÃO A LOTOFÁCIL E A QUINA")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURAL DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()
            


            elif Fundo_Nacional_cultura_lotofacil == 0 and Fundo_Nacional_cultura_quina == 0 and Fundo_Nacional_cultura==0:
                print("NÃO TEM COMO MEDIR A RENTABILIDADE DOS FUNDOS POIS NÃO HOUVE PREMIOS")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURAL DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE CULTURA DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()

            #COMITÊ OLÍMPICO E PARALÍMPICO
            if comite_olimpico>comite_olimpico_quina and comite_olimpico>comite_olimpico_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA O COMITÊ OLIMPICO É A MEGA-SENA")
                print(f"VALOR DO COMITÊ OLIMPICO DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()

            elif comite_olimpico_quina > comite_olimpico and comite_olimpico_quina > comite_olimpico_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA O COMITÊ OLIMPICO É A QUINA")
                print(f"VALOR DO COMITÊ OLIMPICO DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()

            elif comite_olimpico_lotofacil> comite_olimpico_quina and comite_olimpico_lotofacil>comite_olimpico:
                print("A LOTERIA MAIS RENTÁVEL PARA O COMITÊ OLIMPICO É A LOTOFÁCIL")
                print(f"VALOR DO COMITÊ OLIMPICO DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()

            elif comite_olimpico==comite_olimpico_quina and comite_olimpico>comite_olimpico_lotofacil:
                print("AS LOTERIA MAIS RENTÁVEIS PARA O COMITÊ OLIMPICO SÃO A MEGA-SENA E QUINA")
                print(f"VALOR DO COMITÊ OLIMPICO DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()

            elif comite_olimpico==comite_olimpico_lotofacil and comite_olimpico>comite_olimpico_lotofacil:
                print("AS LOTERIA MAIS RENTÁVEIS PARA O COMITÊ OLIMPICO SÃO A MEGA-SENA E LOTOFÁCIL")
                print(f"VALOR DO COMITÊ OLIMPICO DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()

            elif comite_olimpico_lotofacil==comite_olimpico_quina and comite_olimpico_lotofacil>comite_olimpico:
                print("AS LOTERIA MAIS RENTÁVEIS PARA O COMITÊ OLIMPICO SÃO A LOTOFÁCIL E QUINA")
                print(f"VALOR DO COMITÊ OLIMPICO DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()
            
            elif comite_olimpico == 0 and comite_olimpico_lotofacil == 0 and comite_olimpico_quina==0:
                print("NÃO TEM COMO MEDIR A RENTABILIDADE DOS FUNDOS POIS NÃO HOUVE PREMIOS")
                print(f"VALOR DO COMITÊ OLIMPICO DA MEGA-SENA={Fundo_Nacional_cultura:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA QUINA={Fundo_Nacional_cultura_quina:.2f}")
                print(f"VALOR DO COMITÊ OLIMPICO DA LOTOFÁCIL={Fundo_Nacional_cultura_lotofacil:.2f}")
                print()
            
            #FUNDO PENITENCIÁRIO NACIONAL
            if fundo_penitenciario>fundo_penitenciario_lotofacil and fundo_penitenciario>fundo_penitenciario_quina:
                print("A LOTERIA MAIS RENTÁVEL PARA O FUNDO PENITÊNCIÁRIO É A MEGA-SENA")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA MEGA-SENA={fundo_penitenciario:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA QUINA={fundo_penitenciario_quina:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA LOTOFÁCIL={fundo_penitenciario_lotofacil:.2f}")
                print()

            elif fundo_penitenciario_quina>fundo_penitenciario_lotofacil and fundo_penitenciario_quina>fundo_penitenciario:
                print("A LOTERIA MAIS RENTÁVEL PARA O FUNDO PENITÊNCIÁRIO É A QUINA")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA MEGA-SENA={fundo_penitenciario:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA QUINA={fundo_penitenciario_quina:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA LOTOFÁCIL={fundo_penitenciario_lotofacil:.2f}")
                print()

            elif fundo_penitenciario_lotofacil>fundo_penitenciario and fundo_penitenciario_lotofacil>fundo_penitenciario_quina:
                print("A LOTERIA MAIS RENTÁVEL PARA O FUNDO PENITÊNCIÁRIO É A LOTOFÁCIL")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA MEGA-SENA={fundo_penitenciario:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA QUINA={fundo_penitenciario_quina:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA LOTOFÁCIL={fundo_penitenciario_lotofacil:.2f}")
                print()

            elif fundo_penitenciario==fundo_penitenciario_quina and fundo_penitenciario>fundo_penitenciario_lotofacil:
                print("AS LOTERIA MAIS RENTÁVEIS PARA O  FUNDO PENITÊNCIÁRIO SÃO A MEGA-SENA E QUINA")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA MEGA-SENA={fundo_penitenciario:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA QUINA={fundo_penitenciario_quina:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA LOTOFÁCIL={fundo_penitenciario_lotofacil:.2f}")
                print()

            elif fundo_penitenciario==fundo_penitenciario_lotofacil and fundo_penitenciario>fundo_penitenciario_quina:
                print("AS LOTERIA MAIS RENTÁVEIS PARA O  FUNDO PENITÊNCIÁRIO SÃO A MEGA-SENA E LOTOFÁCIL")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA MEGA-SENA={fundo_penitenciario:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA QUINA={fundo_penitenciario_quina:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA LOTOFÁCIL={fundo_penitenciario_lotofacil:.2f}")
                print()

            elif fundo_penitenciario_quina==fundo_penitenciario_lotofacil and fundo_penitenciario_quina>fundo_penitenciario:
                print("AS LOTERIA MAIS RENTÁVEIS PARA O  FUNDO PENITÊNCIÁRIO SÃO A QUINA E LOTOFÁCIL")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA MEGA-SENA={fundo_penitenciario:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA QUINA={fundo_penitenciario_quina:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA LOTOFÁCIL={fundo_penitenciario_lotofacil:.2f}")
                print()
            
            elif fundo_penitenciario_quina == 0 and fundo_penitenciario_lotofacil == 0 and fundo_penitenciario_quina == 0:
                print("NÃO TEM COMO MEDIR A RENTABILIDADE DOS FUNDOS POIS NÃO HOUVE PREMIOS")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA MEGA-SENA={fundo_penitenciario:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA QUINA={fundo_penitenciario_quina:.2f}")
                print(f"VALOR DO FUNDO PENITÊNCIÁRIO NACIONAL DA LOTOFÁCIL={fundo_penitenciario_lotofacil:.2f}")
                print()
            
            #FUNDO NACIONAL SEGURANÇA PÚBLICA
            if fundo_nacional>fundo_nacional_quina and fundo_nacional>fundo_nacional_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA O FUNDO NACIONAL DE SEGURANÇA PÚBLICA É A MEGA-SENA")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA MEGA-SENA={fundo_nacional:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA QUINA={fundo_nacional_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA LOTOFÁCIL={fundo_nacional_lotofacil:.2f}")
                print()

            elif fundo_nacional_quina>fundo_nacional and fundo_nacional_quina>fundo_nacional_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA O FUNDO NACIONAL DE SEGURANÇA PÚBLICA É A QUINA")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA MEGA-SENA={fundo_nacional:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA QUINA={fundo_nacional_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA LOTOFÁCIL={fundo_nacional_lotofacil:.2f}")
                print()

            elif fundo_nacional_lotofacil>fundo_nacional_quina and fundo_nacional_lotofacil>fundo_nacional:
                print("A LOTERIA MAIS RENTÁVEL PARA O FUNDO NACIONAL DE SEGURANÇA PÚBLICA É A LOTOFÁCIL")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA MEGA-SENA={fundo_nacional:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA QUINA={fundo_nacional_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA LOTOFÁCIL={fundo_nacional_lotofacil:.2f}")
                print()

            elif  fundo_nacional== fundo_nacional_quina and fundo_nacional> fundo_nacional_lotofacil:
                print("AS LOTERIA MAIS RENTÁVEIS PARA O  FUNDO NACIONAL DE SEGURANÇA PÚBLICA SÃO A MEGA-SENA E QUINA")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA MEGA-SENA={fundo_nacional:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA QUINA={fundo_nacional_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA LOTOFÁCIL={fundo_nacional_lotofacil:.2f}")
                print()
            elif fundo_nacional== fundo_nacional_lotofacil and  fundo_nacional> fundo_nacional_quina:
                print("AS LOTERIA MAIS RENTÁVEIS PARA O  FUNDO NACIONAL DE SEGURANÇA PÚBLICA SÃO A MEGA-SENA E LOTOFÁCIL")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA MEGA-SENA={fundo_nacional:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA QUINA={fundo_nacional_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA LOTOFÁCIL={fundo_nacional_lotofacil:.2f}")
                print()
            elif  fundo_nacional_quina== fundo_nacional_lotofacil and fundo_nacional_quina> fundo_nacional:
                print("AS LOTERIA MAIS RENTÁVEIS PARA O  FUNDO NACIONAL DE SEGURANÇA PÚBLICA SÃO A QUINA E LOTOFÁCIL")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA MEGA-SENA={fundo_nacional:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA QUINA={fundo_nacional_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA LOTOFÁCIL={fundo_nacional_lotofacil:.2f}")
                print()
            
            elif fundo_nacional_quina == 0 and  fundo_nacional_lotofacil == 0 and  fundo_nacional_quina == 0:
                print("NÃO TEM COMO MEDIR A RENTABILIDADE DOS FUNDOS POIS NÃO HOUVE PREMIOS")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA MEGA-SENA={fundo_nacional:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA QUINA={fundo_nacional_quina:.2f}")
                print(f"VALOR DO FUNDO NACIONAL DE SEGURANÇA PÚBLICA DA LOTOFÁCIL={fundo_nacional_lotofacil:.2f}")
                print()
            
            #CUSTOS OPERACIONAIS(CAIXA)
            if custos_operacionais>custos_operacionais_quina and custos_operacionais>custos_operacionais_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA A CAIXA É A MEGA-SENA")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA MEGA-SENA={custos_operacionais:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA QUINA={custos_operacionais_quina:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA LOTOFÁCIL={custos_operacionais_lotofacil:.2f}")
                print()

            elif custos_operacionais_quina>custos_operacionais and custos_operacionais_quina>custos_operacionais_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA A CAIXA É A QUINA")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA MEGA-SENA={custos_operacionais:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA QUINA={custos_operacionais_quina:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA LOTOFÁCIL={custos_operacionais_lotofacil:.2f}")
                print()

            elif custos_operacionais_lotofacil>custos_operacionais and custos_operacionais_lotofacil>custos_operacionais_quina:
                print("A LOTERIA MAIS RENTÁVEL PARA A CAIXA É A LOTOFÁCIL")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA MEGA-SENA={custos_operacionais:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA QUINA={custos_operacionais_quina:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA LOTOFÁCIL={custos_operacionais_lotofacil:.2f}")
                print()

            elif  custos_operacionais== custos_operacionais_quina and custos_operacionais> custos_operacionais_lotofacil:
                print("AS LOTERIA MAIS RENTÁVEIS PARA A CAIXA SÃO A MEGA-SENA E QUINA")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA MEGA-SENA={custos_operacionais:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA QUINA={custos_operacionais_quina:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA LOTOFÁCIL={custos_operacionais_lotofacil:.2f}")
                print()
            elif custos_operacionais== custos_operacionais_lotofacil and  custos_operacionais> custos_operacionais_quina:
                print("AS LOTERIA MAIS RENTÁVEIS PARA A CAIXA SÃO A MEGA-SENA E LOTOFÁCIL")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA MEGA-SENA={custos_operacionais:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA QUINA={custos_operacionais_quina:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA LOTOFÁCIL={custos_operacionais_lotofacil:.2f}")
                print()
            elif   custos_operacionais_quina ==  custos_operacionais_lotofacil and  custos_operacionais_quina >  custos_operacionais:
                print("AS LOTERIA MAIS RENTÁVEIS PARA A CAIXA SÃO A QUINA E LOTOFÁCIL")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA MEGA-SENA={custos_operacionais:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA QUINA={custos_operacionais_quina:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA LOTOFÁCIL={custos_operacionais_lotofacil:.2f}")
                print()
            
            elif  custos_operacionais_quina == 0 and   custos_operacionais_lotofacil == 0 and   custos_operacionais_quina == 0:
                print("NÃO TEM COMO MEDIR A RENTABILIDADE DOS FUNDOS POIS NÃO HOUVE PREMIOS")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA MEGA-SENA={custos_operacionais:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA QUINA={custos_operacionais_quina:.2f}")
                print(f"VALOR DOS CUSTOS OPERACIONAIS DA LOTOFÁCIL={custos_operacionais_lotofacil:.2f}")
                print()
            
             #outros encargos
            if outros_encargos>outros_encargos_quina and outros_encargos>outros_encargos_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA OS OUTROS ENCARGOS E TAXAS LEGAIS É A MEGA-SENA")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA MEGA-SENA={outros_encargos:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA QUINA={outros_encargos_quina:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA LOTOFÁCIL={outros_encargos_lotofacil:.2f}")
                print()

            elif outros_encargos_quina>outros_encargos and outros_encargos_quina>outros_encargos_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA OS OUTROS ENCARGOS E TAXAS LEGAIS É A QUINA ")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA MEGA-SENA={outros_encargos:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA QUINA={outros_encargos_quina:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA LOTOFÁCIL={outros_encargos_lotofacil:.2f}")
                print()


            elif outros_encargos_lotofacil>outros_encargos and outros_encargos_lotofacil>outros_encargos_quina:
                print("A LOTERIA MAIS RENTÁVEL PARA OS OUTROS ENCARGOS E TAXAS LEGAIS É A LOTOFÁCIL ")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA MEGA-SENA={outros_encargos:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA QUINA={outros_encargos_quina:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA LOTOFÁCIL={outros_encargos_lotofacil:.2f}")
                print()
            elif outros_encargos== outros_encargos_quina and outros_encargos> outros_encargos_lotofacil:
                print("A LOTERIA MAIS RENTÁVEL PARA OS OUTROS ENCARGOS E TAXAS LEGAIS É A MEGA-SENA E A QUINA ")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA MEGA-SENA={outros_encargos:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA QUINA={outros_encargos_quina:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA LOTOFÁCIL={outros_encargos_lotofacil:.2f}")
                print()
            elif outros_encargos== outros_encargos_lotofacil and  outros_encargos > outros_encargos_quina:
                print("A LOTERIA MAIS RENTÁVEL PARA OS OUTROS ENCARGOS E TAXAS LEGAIS É A MEGA-SENA E A LOTOFÁCIL ")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA MEGA-SENA={outros_encargos:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA QUINA={outros_encargos_quina:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA LOTOFÁCIL={outros_encargos_lotofacil:.2f}")
                print()
            elif outros_encargos_quina== outros_encargos_lotofacil and  outros_encargos_quina > outros_encargos:
                print("A LOTERIA MAIS RENTÁVEL PARA OS OUTROS ENCARGOS E TAXAS LEGAIS É A QUINA E A LOTOFÁCIL ")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA MEGA-SENA={outros_encargos:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA QUINA={outros_encargos_quina:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA LOTOFÁCIL={outros_encargos_lotofacil:.2f}")
                print()
            
            elif  custos_operacionais_quina == 0 and   custos_operacionais_lotofacil == 0 and   custos_operacionais == 0:
                print("NÃO TEM COMO MEDIR A RENTABILIDADE DOS FUNDOS POIS NÃO HOUVE PREMIOS ")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA MEGA-SENA={outros_encargos:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA QUINA={outros_encargos_quina:.2f}")
                print(f"VALOR DOS OUTROS ENCARGOS E TAXAS LEGAIS DA LOTOFÁCIL={outros_encargos_lotofacil:.2f}")
                print()
            
            

        case _:print("Opção inválida")
    opção=input("digite a opção que você quer escolher:")























 



