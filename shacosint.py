#!/usr/bin/env python3
"""
Ferramenta de Reconhecimento OSINT - Apenas para Fins Educacionais
Feito por Shaco
GitHub: https://github.com/shaco

Esta ferramenta busca informações publicamente disponíveis de várias fontes.
Use com responsabilidade e apenas para fins legítimos, como:
- Encontrar suas próprias informações online
- Pesquisa acadêmica
- Treinamento de conscientização em segurança
- Análise de pegada digital

AVISO: Esta ferramenta é apenas para fins educacionais.
Sempre respeite as leis de privacidade e os termos de serviço dos sites.
"""

import requests
import json
import argparse
import sys
import time
from typing import Dict, List, Optional
from urllib.parse import quote
import re
from colorama import init, Fore, Back, Style

# Inicializa colorama para saída colorida entre plataformas
init(autoreset=True)

class FerramentaOSINT:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.resultados = []
        
    def exibir_banner(self):
        """Exibe o banner da ferramenta"""
        banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════════════╗
║           FERRAMENTA DE RECONHECIMENTO OSINT v1.0            ║
║                    Feito por Shaco                           ║
║              Apenas para Fins Educacionais                   ║
╚══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
        """
        print(banner)
        
    def buscar_github(self, consulta: str) -> List[Dict]:
        """Busca informações de usuários no GitHub"""
        resultados = []
        try:
            # API de Usuários do GitHub
            url = f"https://api.github.com/search/users?q={quote(consulta)}"
            resposta = requests.get(url, headers=self.headers, timeout=10)
            
            if resposta.status_code == 200:
                dados = resposta.json()
                for usuario in dados.get('items', [])[:5]:
                    resultados.append({
                        'fonte': 'GitHub',
                        'tipo': 'Perfil de Usuário',
                        'dados': f"Nome de usuário: {usuario.get('login')}\nURL: {usuario.get('html_url')}\nAvatar: {usuario.get('avatar_url')}"
                    })
            
            time.sleep(1)  # Limitação de taxa
        except Exception as e:
            resultados.append({
                'fonte': 'GitHub',
                'tipo': 'Erro',
                'dados': f"Erro: {str(e)}"
            })
        
        return resultados
    
    def buscar_haveibeenpwned(self, email: str) -> List[Dict]:
        """Verifica se o email aparece em vazamentos de dados (API pública sem chave)"""
        resultados = []
        try:
            # Nota: Isso requer uma chave de API para funcionalidade completa
            # Esta é apenas uma demonstração da estrutura do endpoint
            url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{quote(email)}"
            resposta = requests.get(url, headers=self.headers, timeout=10)
            
            if resposta.status_code == 401:
                resultados.append({
                    'fonte': 'HaveIBeenPwned',
                    'tipo': 'Informação',
                    'dados': "Chave de API necessária para verificação completa de vazamentos. Visite haveibeenpwned.com para verificação manual."
                })
        except Exception as e:
            resultados.append({
                'fonte': 'HaveIBeenPwned',
                'tipo': 'Erro',
                'dados': f"Erro: {str(e)}"
            })
        
        return resultados
    
    def buscar_validacao_telefone(self, telefone: str) -> List[Dict]:
        """Validação básica de formato de número de telefone e consulta"""
        resultados = []
        try:
            # Limpa o número de telefone
            telefone_limpo = re.sub(r'[\s\-\(\)\.]', '', telefone)
            
            # Validação básica de formato
            if re.match(r'^\+?[\d]{10,15}$', telefone_limpo):
                resultados.append({
                    'fonte': 'Validação de Telefone',
                    'tipo': 'Verificação de Formato',
                    'dados': f"Formato de telefone válido: {telefone_limpo}\nCódigo do país: {telefone_limpo[:2] if telefone_limpo.startswith('+') else 'Não especificado'}"
                })
            else:
                resultados.append({
                    'fonte': 'Validação de Telefone',
                    'tipo': 'Aviso',
                    'dados': f"Formato de telefone inválido: {telefone}"
                })
        except Exception as e:
            resultados.append({
                'fonte': 'Validação de Telefone',
                'tipo': 'Erro',
                'dados': f"Erro: {str(e)}"
            })
        
        return resultados
    
    def buscar_google_dorks(self, consulta: str) -> List[Dict]:
        """Gera consultas de pesquisa do Google para busca manual"""
        resultados = []
        
        dorks = {
            'Busca de Email': f'"{consulta}" AND (email OR contato)',
            'Redes Sociais': f'site:linkedin.com OR site:twitter.com OR site:facebook.com "{consulta}"',
            'Registros Públicos': f'"{consulta}" AND (público OR diretório OR perfil)',
            'Busca de Documentos': f'filetype:pdf OR filetype:doc OR filetype:txt "{consulta}"'
        }
        
        for tipo_dork, consulta_dork in dorks.items():
            resultados.append({
                'fonte': 'Google Dorks',
                'tipo': tipo_dork,
                'dados': f"Pesquisa Google: {consulta_dork}"
            })
        
        return resultados
    
    def analisar_formato_email(self, email: str) -> List[Dict]:
        """Analisa o formato do email e fornece informações"""
        resultados = []
        
        try:
            # Valida o formato do email
            if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
                dominio = email.split('@')[1]
                nome_usuario = email.split('@')[0]
                
                resultados.append({
                    'fonte': 'Análise de Email',
                    'tipo': 'Validação de Formato',
                    'dados': f"Formato de email válido\nNome de usuário: {nome_usuario}\nDomínio: {dominio}"
                })
                
                # Informações de provedores comuns de email
                provedores = {
                    'gmail.com': 'Google - Pessoal/Profissional',
                    'yahoo.com': 'Yahoo - Pessoal',
                    'outlook.com': 'Microsoft - Pessoal/Profissional',
                    'hotmail.com': 'Microsoft - Legado',
                    'protonmail.com': 'ProtonMail - Focado em privacidade',
                    'icloud.com': 'Apple - Pessoal'
                }
                
                if dominio in provedores:
                    resultados.append({
                        'fonte': 'Análise de Email',
                        'tipo': 'Informação do Provedor',
                        'dados': f"Provedor: {provedores[dominio]}"
                    })
            else:
                resultados.append({
                    'fonte': 'Análise de Email',
                    'tipo': 'Aviso',
                    'dados': f"Formato de email inválido: {email}"
                })
        except Exception as e:
            resultados.append({
                'fonte': 'Análise de Email',
                'tipo': 'Erro',
                'dados': f"Erro: {str(e)}"
            })
        
        return resultados
    
    def detectar_tipo_busca(self, consulta: str) -> str:
        """Detecta o tipo de busca baseado no padrão de entrada"""
        # Padrão de email
        if re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', consulta):
            return 'email'
        
        # Padrão de telefone (básico)
        if re.match(r'^\+?[\d\s\-\(\)\.]{10,}$', consulta) and len(re.sub(r'[\s\-\(\)\.]', '', consulta)) >= 10:
            return 'telefone'
        
        # Padrão para busca de apelido/nome
        return 'apelido'
    
    def realizar_busca(self, consulta: str, tipo_busca: Optional[str] = None):
        """Orquestração principal da busca"""
        self.exibir_banner()
        
        if not tipo_busca:
            tipo_busca = self.detectar_tipo_busca(consulta)
        
        print(f"{Fore.YELLOW}[*] Tipo de Busca: {tipo_busca.upper()}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}[*] Consulta: {consulta}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}[*] Iniciando busca...{Style.RESET_ALL}\n")
        
        # Realiza buscas baseadas no tipo
        todos_resultados = []
        
        if tipo_busca == 'email':
            print(f"{Fore.GREEN}[+] Realizando buscas baseadas em email...{Style.RESET_ALL}")
            todos_resultados.extend(self.analisar_formato_email(consulta))
            todos_resultados.extend(self.buscar_haveibeenpwned(consulta))
            todos_resultados.extend(self.buscar_google_dorks(consulta))
            
        elif tipo_busca == 'telefone':
            print(f"{Fore.GREEN}[+] Realizando buscas baseadas em telefone...{Style.RESET_ALL}")
            todos_resultados.extend(self.buscar_validacao_telefone(consulta))
            todos_resultados.extend(self.buscar_google_dorks(consulta))
            
        elif tipo_busca == 'apelido':
            print(f"{Fore.GREEN}[+] Realizando buscas baseadas em apelido/nome...{Style.RESET_ALL}")
            todos_resultados.extend(self.buscar_github(consulta))
            todos_resultados.extend(self.buscar_google_dorks(consulta))
        
        # Exibe resultados
        self.exibir_resultados(todos_resultados)
        
        # Exporta resultados
        self.exportar_resultados(todos_resultados, consulta, tipo_busca)
    
    def exibir_resultados(self, resultados: List[Dict]):
        """Exibe resultados em formato organizado"""
        print(f"\n{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}RESULTADOS DA BUSCA{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")
        
        if not resultados:
            print(f"{Fore.RED}Nenhum resultado encontrado.{Style.RESET_ALL}")
            return
        
        for i, resultado in enumerate(resultados, 1):
            cor_fonte = Fore.GREEN if 'Erro' not in resultado['tipo'] else Fore.RED
            cor_tipo = Fore.YELLOW if 'Aviso' not in resultado['tipo'] else Fore.RED
            
            print(f"{Fore.WHITE}[{i}] {cor_fonte}{resultado['fonte']}{Style.RESET_ALL} - {cor_tipo}{resultado['tipo']}{Style.RESET_ALL}")
            print(f"{Fore.CYAN}{'─'*40}{Style.RESET_ALL}")
            print(f"{resultado['dados']}")
            print(f"{Fore.CYAN}{'─'*40}{Style.RESET_ALL}\n")
    
    def exportar_resultados(self, resultados: List[Dict], consulta: str, tipo_busca: str):
        """Exporta resultados para arquivo JSON"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        nome_arquivo = f"resultados_osint_{tipo_busca}_{timestamp}.json"
        
        dados_exportacao = {
            'consulta': consulta,
            'tipo_busca': tipo_busca,
            'timestamp': time.strftime("%Y-%m-%d %H:%M:%S"),
            'ferramenta': 'Ferramenta de Reconhecimento OSINT',
            'autor': 'Shaco',
            'resultados': resultados
        }
        
        try:
            with open(nome_arquivo, 'w', encoding='utf-8') as f:
                json.dump(dados_exportacao, f, indent=2, ensure_ascii=False)
            print(f"{Fore.GREEN}[+] Resultados exportados para: {nome_arquivo}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}[-] Falha ao exportar resultados: {str(e)}{Style.RESET_ALL}")

def principal():
    """Função principal"""
    parser = argparse.ArgumentParser(
        description='Ferramenta de Reconhecimento OSINT - Busca informações públicas (Fins Educacionais)',
        epilog='Feito por Shaco - Apenas para fins educacionais',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        'consulta',
        help='Consulta de busca (email, número de telefone ou apelido/nome)'
    )
    
    parser.add_argument(
        '-t', '--tipo',
        choices=['email', 'telefone', 'apelido'],
        help='Especifica o tipo de busca (email, telefone ou apelido)'
    )
    
    parser.add_argument(
        '-v', '--versao',
        action='version',
        version='Ferramenta de Reconhecimento OSINT v1.0 - Feito por Shaco'
    )
    
    args = parser.parse_args()
    
    # Cria instância da ferramenta e realiza busca
    ferramenta = FerramentaOSINT()
    
    try:
        ferramenta.realizar_busca(args.consulta, args.tipo)
    except KeyboardInterrupt:
        print(f"\n{Fore.YELLOW}[!] Busca interrompida pelo usuário{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"{Fore.RED}[!] Ocorreu um erro: {str(e)}{Style.RESET_ALL}")
        sys.exit(1)

if __name__ == "__main__":
    principal()