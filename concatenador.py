"""
Módulo de concatenação de vídeos usando FFmpeg.
Gera todas as combinações possíveis de gancho + corpo + cta.
"""

import os
import subprocess
import tempfile
from itertools import product
from pathlib import Path
from typing import List, Tuple, Callable, Optional


# Extensões de vídeo suportadas
VIDEO_EXTENSIONS = {'.mp4', '.mov', '.avi', '.mkv', '.wmv', '.flv', '.webm'}


def get_video_files(folder_path: str) -> List[str]:
    """
    Retorna lista de arquivos de vídeo em uma pasta.
    
    Args:
        folder_path: Caminho da pasta a ser escaneada
        
    Returns:
        Lista de caminhos completos dos arquivos de vídeo encontrados
    """
    if not os.path.exists(folder_path):
        return []
    
    videos = []
    for file in os.listdir(folder_path):
        if Path(file).suffix.lower() in VIDEO_EXTENSIONS:
            videos.append(os.path.join(folder_path, file))
    
    return sorted(videos)


def generate_combinations(
    ganchos: List[str],
    corpos: List[str],
    ctas: List[str]
) -> List[Tuple[str, str, str]]:
    """
    Gera todas as combinações possíveis de gancho + corpo + cta.
    
    Args:
        ganchos: Lista de caminhos dos vídeos de gancho
        corpos: Lista de caminhos dos vídeos de corpo
        ctas: Lista de caminhos dos vídeos de cta
        
    Returns:
        Lista de tuplas (gancho, corpo, cta) com todas as combinações
    """
    return list(product(ganchos, corpos, ctas))


def get_safe_filename(filepath: str) -> str:
    """
    Extrai o nome do arquivo sem extensão de forma segura.
    
    Args:
        filepath: Caminho completo do arquivo
        
    Returns:
        Nome do arquivo sem extensão
    """
    return Path(filepath).stem


def get_ffmpeg_path() -> str:
    """Retorna o caminho do FFmpeg (usa o que vem com imageio_ffmpeg)."""
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except:
        return "ffmpeg"  # Tenta usar o ffmpeg do sistema


def concatenate_videos(
    gancho_path: str,
    corpo_path: str,
    cta_path: str,
    output_path: str,
    progress_callback: Optional[Callable[[str], None]] = None
) -> bool:
    """
    Concatena três vídeos (gancho + corpo + cta) em um único arquivo usando FFmpeg.
    O vídeo final é processado em alta qualidade e acelerado em 1.2x.
    
    Args:
        gancho_path: Caminho do vídeo de gancho
        corpo_path: Caminho do vídeo de corpo
        cta_path: Caminho do vídeo de cta
        output_path: Caminho do arquivo de saída
        progress_callback: Função opcional para reportar progresso
        
    Returns:
        True se a concatenação foi bem sucedida, False caso contrário
    """
    temp_file = None
    
    try:
        if progress_callback:
            progress_callback("Preparando...")
        
        # Criar arquivo temporário com a lista de vídeos
        temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False, encoding='utf-8')
        
        # Escrever os caminhos dos vídeos no formato do FFmpeg
        for video_path in [gancho_path, corpo_path, cta_path]:
            # Escapar caracteres especiais no caminho
            escaped_path = video_path.replace("\\", "/").replace("'", "'\\''")
            temp_file.write(f"file '{escaped_path}'\n")
        
        temp_file.close()
        
        if progress_callback:
            progress_callback("Concatenando com FFmpeg em alta qualidade (1.1x)...")
        
        ffmpeg_path = get_ffmpeg_path()
        
        # Comando FFmpeg para concatenar com alta qualidade e velocidade 1.1x
        # Usando filtros para acelerar vídeo e áudio em 1.1x
        cmd = [
            ffmpeg_path,
            '-y',  # Sobrescrever arquivo de saída
            '-f', 'concat',
            '-safe', '0',
            '-i', temp_file.name,
            # Filtros para acelerar vídeo e áudio em 1.1x
            '-filter_complex', '[0:v]setpts=PTS/1.1[v];[0:a]atempo=1.1[a]',
            '-map', '[v]',
            '-map', '[a]',
            # Codec de vídeo: H.264 com alta qualidade
            '-c:v', 'libx264',
            '-crf', '18',  # CRF 18 = alta qualidade (0-51, menor = melhor qualidade)
            '-preset', 'slow',  # Preset mais lento = melhor qualidade
            '-profile:v', 'high',  # Profile high para melhor compatibilidade
            '-level', '4.2',  # Level 4.2 para suportar resoluções altas
            '-pix_fmt', 'yuv420p',  # Formato de pixel compatível
            # Codec de áudio: AAC com alta qualidade
            '-c:a', 'aac',
            '-b:a', '192k',  # Bitrate de áudio alto para melhor qualidade
            '-ar', '48000',  # Sample rate alto
            output_path
        ]
        
        # Executar FFmpeg
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
        )
        
        if result.returncode != 0:
            if progress_callback:
                progress_callback(f"Erro FFmpeg: {result.stderr[:100]}")
            return False
        
        if progress_callback:
            progress_callback("Concluido!")
        
        return True
        
    except Exception as e:
        if progress_callback:
            progress_callback(f"Erro: {str(e)}")
        return False
        
    finally:
        # Remover arquivo temporário
        if temp_file and os.path.exists(temp_file.name):
            try:
                os.unlink(temp_file.name)
            except:
                pass


def process_all_combinations(
    gancho_folder: str,
    corpo_folder: str,
    cta_folder: str,
    output_folder: str,
    progress_callback: Optional[Callable[[int, int, str], None]] = None
) -> Tuple[int, int]:
    """
    Processa todas as combinações de vídeos.
    
    Args:
        gancho_folder: Pasta com vídeos de gancho
        corpo_folder: Pasta com vídeos de corpo
        cta_folder: Pasta com vídeos de cta
        output_folder: Pasta de saída
        progress_callback: Função (current, total, message) para reportar progresso
        
    Returns:
        Tupla (sucessos, falhas)
    """
    # Obter vídeos de cada pasta
    ganchos = get_video_files(gancho_folder)
    corpos = get_video_files(corpo_folder)
    ctas = get_video_files(cta_folder)
    
    # Gerar combinações
    combinations = generate_combinations(ganchos, corpos, ctas)
    total = len(combinations)
    
    if total == 0:
        return (0, 0)
    
    # Criar pasta de saída se não existir
    os.makedirs(output_folder, exist_ok=True)
    
    sucessos = 0
    falhas = 0
    
    for i, (gancho, corpo, cta) in enumerate(combinations, 1):
        # Gerar nome do arquivo de saída
        gancho_name = get_safe_filename(gancho)
        corpo_name = get_safe_filename(corpo)
        cta_name = get_safe_filename(cta)
        
        output_filename = f"combo_{i:03d}_{gancho_name}_{corpo_name}_{cta_name}.mp4"
        output_path = os.path.join(output_folder, output_filename)
        
        if progress_callback:
            progress_callback(i, total, f"[{i}/{total}] {output_filename}")
        
        # Função de callback interna para status detalhado
        def detail_callback(msg):
            if progress_callback:
                progress_callback(i, total, f"[{i}/{total}] {msg}")
        
        # Concatenar
        success = concatenate_videos(gancho, corpo, cta, output_path, detail_callback)
        
        if success:
            sucessos += 1
        else:
            falhas += 1
    
    return (sucessos, falhas)
