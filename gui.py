"""
Interface gráfica para o concatenador de vídeos usando CustomTkinter.
"""

import os
import threading
import customtkinter as ctk
from tkinter import filedialog, messagebox
from typing import Optional

from concatenador import get_video_files, generate_combinations, process_all_combinations


# Configuração do tema
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class ConcatenadorApp(ctk.CTk):
    """Aplicação principal do concatenador de vídeos."""
    
    def __init__(self):
        super().__init__()
        
        # Configuração da janela
        self.title("Concatenador de Vídeos Criativos")
        self.geometry("800x700")
        self.minsize(700, 600)
        
        # Variáveis para armazenar os caminhos
        self.gancho_folder: Optional[str] = None
        self.corpo_folder: Optional[str] = None
        self.cta_folder: Optional[str] = None
        self.output_folder: Optional[str] = None
        
        # Flag para controle de processamento
        self.processing = False
        
        # Criar interface
        self._create_widgets()
        
    def _create_widgets(self):
        """Cria todos os widgets da interface."""
        
        # Frame principal com padding
        main_frame = ctk.CTkFrame(self, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Título
        title_label = ctk.CTkLabel(
            main_frame,
            text="Concatenador de Videos",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=(0, 5))
        
        subtitle_label = ctk.CTkLabel(
            main_frame,
            text="Combine seus videos de Gancho + Corpo + CTA",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        subtitle_label.pack(pady=(0, 10))
        
        # Frame para seleção de pastas
        folders_frame = ctk.CTkFrame(main_frame)
        folders_frame.pack(fill="x", pady=5)
        
        folders_title = ctk.CTkLabel(
            folders_frame,
            text="Pastas de Entrada",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        folders_title.pack(anchor="w", padx=15, pady=(10, 5))
        
        # Gancho
        self.gancho_frame = self._create_folder_selector(
            folders_frame,
            "Gancho",
            "",
            self._select_gancho_folder
        )
        self.gancho_label = self.gancho_frame.label
        
        # Corpo
        self.corpo_frame = self._create_folder_selector(
            folders_frame,
            "Corpo",
            "",
            self._select_corpo_folder
        )
        self.corpo_label = self.corpo_frame.label
        
        # CTA
        self.cta_frame = self._create_folder_selector(
            folders_frame,
            "CTA",
            "",
            self._select_cta_folder
        )
        self.cta_label = self.cta_frame.label
        
        # Frame para pasta de saída
        output_frame = ctk.CTkFrame(main_frame)
        output_frame.pack(fill="x", pady=5)
        
        output_title = ctk.CTkLabel(
            output_frame,
            text="Pasta de Saida",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        output_title.pack(anchor="w", padx=15, pady=(10, 5))
        
        self.output_selector = self._create_folder_selector(
            output_frame,
            "Saida",
            "",
            self._select_output_folder
        )
        self.output_label = self.output_selector.label
        
        # Frame de informações
        info_frame = ctk.CTkFrame(main_frame)
        info_frame.pack(fill="x", pady=5)
        
        info_title = ctk.CTkLabel(
            info_frame,
            text="Resumo",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        info_title.pack(anchor="w", padx=15, pady=(10, 5))
        
        # Labels de contagem
        counts_frame = ctk.CTkFrame(info_frame, fg_color="transparent")
        counts_frame.pack(fill="x", padx=15, pady=(0, 10))
        
        self.gancho_count = ctk.CTkLabel(
            counts_frame,
            text="Ganchos: 0",
            font=ctk.CTkFont(size=12)
        )
        self.gancho_count.pack(side="left", padx=5)
        
        self.corpo_count = ctk.CTkLabel(
            counts_frame,
            text="Corpos: 0",
            font=ctk.CTkFont(size=12)
        )
        self.corpo_count.pack(side="left", padx=5)
        
        self.cta_count = ctk.CTkLabel(
            counts_frame,
            text="CTAs: 0",
            font=ctk.CTkFont(size=12)
        )
        self.cta_count.pack(side="left", padx=5)
        
        self.total_combinations = ctk.CTkLabel(
            counts_frame,
            text="Total: 0",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#3B8ED0"
        )
        self.total_combinations.pack(side="right", padx=5)
        
        # Barra de progresso
        progress_frame = ctk.CTkFrame(main_frame)
        progress_frame.pack(fill="x", pady=5)
        
        self.progress_bar = ctk.CTkProgressBar(progress_frame, height=15)
        self.progress_bar.pack(fill="x", padx=15, pady=10)
        self.progress_bar.set(0)
        
        self.status_label = ctk.CTkLabel(
            progress_frame,
            text="Aguardando selecao das pastas...",
            font=ctk.CTkFont(size=11)
        )
        self.status_label.pack(pady=(0, 10))
        
        # Log de texto
        log_frame = ctk.CTkFrame(main_frame)
        log_frame.pack(fill="both", expand=True, pady=5)
        
        log_title = ctk.CTkLabel(
            log_frame,
            text="Log",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        log_title.pack(anchor="w", padx=15, pady=(10, 5))
        
        self.log_text = ctk.CTkTextbox(log_frame, height=80)
        self.log_text.pack(fill="both", expand=True, padx=15, pady=(0, 10))
        
        # Botão de processar - FIXO NA PARTE INFERIOR
        self.process_button = ctk.CTkButton(
            main_frame,
            text="INICIAR PROCESSAMENTO",
            font=ctk.CTkFont(size=14, weight="bold"),
            height=45,
            fg_color="#28a745",
            hover_color="#218838",
            command=self._start_processing
        )
        self.process_button.pack(fill="x", pady=(10, 0))
        
    def _create_folder_selector(self, parent, name: str, icon: str, command) -> ctk.CTkFrame:
        """Cria um seletor de pasta."""
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", padx=15, pady=3)
        
        button = ctk.CTkButton(
            frame,
            text=f"Selecionar {name}",
            width=150,
            height=28,
            command=command
        )
        button.pack(side="left")
        
        label = ctk.CTkLabel(
            frame,
            text="Nenhuma pasta selecionada",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        label.pack(side="left", padx=15)
        
        # Armazenar referência ao label no frame
        frame.label = label
        
        return frame
    
    def _select_gancho_folder(self):
        """Seleciona a pasta de ganchos."""
        folder = filedialog.askdirectory(title="Selecione a pasta de Ganchos")
        if folder:
            self.gancho_folder = folder
            videos = get_video_files(folder)
            self.gancho_label.configure(text=f"{os.path.basename(folder)} ({len(videos)} videos)")
            self._update_counts()
            self._log(f"Pasta de ganchos selecionada: {folder}")
    
    def _select_corpo_folder(self):
        """Seleciona a pasta de corpos."""
        folder = filedialog.askdirectory(title="Selecione a pasta de Corpos")
        if folder:
            self.corpo_folder = folder
            videos = get_video_files(folder)
            self.corpo_label.configure(text=f"{os.path.basename(folder)} ({len(videos)} videos)")
            self._update_counts()
            self._log(f"Pasta de corpos selecionada: {folder}")
    
    def _select_cta_folder(self):
        """Seleciona a pasta de CTAs."""
        folder = filedialog.askdirectory(title="Selecione a pasta de CTAs")
        if folder:
            self.cta_folder = folder
            videos = get_video_files(folder)
            self.cta_label.configure(text=f"{os.path.basename(folder)} ({len(videos)} videos)")
            self._update_counts()
            self._log(f"Pasta de CTAs selecionada: {folder}")
    
    def _select_output_folder(self):
        """Seleciona a pasta de saída."""
        folder = filedialog.askdirectory(title="Selecione a pasta de Saída")
        if folder:
            self.output_folder = folder
            self.output_label.configure(text=os.path.basename(folder))
            self._log(f"Pasta de saída selecionada: {folder}")
            # Iniciar processamento automaticamente se todas as pastas estiverem selecionadas
            self._try_auto_start()
    
    def _try_auto_start(self):
        """Tenta iniciar o processamento automaticamente se todas as pastas estiverem prontas."""
        if self.processing:
            return
        
        # Verificar se todas as pastas estão selecionadas e têm vídeos
        if not all([self.gancho_folder, self.corpo_folder, self.cta_folder, self.output_folder]):
            return
        
        ganchos = get_video_files(self.gancho_folder)
        corpos = get_video_files(self.corpo_folder)
        ctas = get_video_files(self.cta_folder)
        
        if ganchos and corpos and ctas:
            self._log("Todas as pastas selecionadas! Iniciando processamento automatico...")
            self._start_processing()
    
    def _update_counts(self):
        """Atualiza as contagens de vídeos e combinações."""
        ganchos = len(get_video_files(self.gancho_folder)) if self.gancho_folder else 0
        corpos = len(get_video_files(self.corpo_folder)) if self.corpo_folder else 0
        ctas = len(get_video_files(self.cta_folder)) if self.cta_folder else 0
        
        self.gancho_count.configure(text=f"Ganchos: {ganchos}")
        self.corpo_count.configure(text=f"Corpos: {corpos}")
        self.cta_count.configure(text=f"CTAs: {ctas}")
        
        total = ganchos * corpos * ctas
        self.total_combinations.configure(text=f"Total de combinações: {total}")
        
        if total > 0:
            self.status_label.configure(text=f"Pronto para processar {total} combinacoes")
        else:
            self.status_label.configure(text="Aguardando selecao das pastas...")
    
    def _log(self, message: str):
        """Adiciona uma mensagem ao log."""
        self.log_text.insert("end", f"{message}\n")
        self.log_text.see("end")
    
    def _validate_folders(self) -> bool:
        """Valida se todas as pastas foram selecionadas e têm vídeos."""
        if not self.gancho_folder:
            messagebox.showerror("Erro", "Selecione a pasta de Ganchos!")
            return False
        if not self.corpo_folder:
            messagebox.showerror("Erro", "Selecione a pasta de Corpos!")
            return False
        if not self.cta_folder:
            messagebox.showerror("Erro", "Selecione a pasta de CTAs!")
            return False
        if not self.output_folder:
            messagebox.showerror("Erro", "Selecione a pasta de Saída!")
            return False
        
        ganchos = get_video_files(self.gancho_folder)
        corpos = get_video_files(self.corpo_folder)
        ctas = get_video_files(self.cta_folder)
        
        if not ganchos:
            messagebox.showerror("Erro", "Nenhum vídeo encontrado na pasta de Ganchos!")
            return False
        if not corpos:
            messagebox.showerror("Erro", "Nenhum vídeo encontrado na pasta de Corpos!")
            return False
        if not ctas:
            messagebox.showerror("Erro", "Nenhum vídeo encontrado na pasta de CTAs!")
            return False
        
        return True
    
    def _start_processing(self):
        """Inicia o processamento em uma thread separada."""
        if self.processing:
            messagebox.showwarning("Aviso", "Processamento já em andamento!")
            return
        
        if not self._validate_folders():
            return
        
        self.processing = True
        self.process_button.configure(state="disabled", text="PROCESSANDO...")
        self.progress_bar.set(0)
        
        # Iniciar thread de processamento
        thread = threading.Thread(target=self._process_videos, daemon=True)
        thread.start()
    
    def _process_videos(self):
        """Processa todos os vídeos (executado em thread separada)."""
        def progress_callback(current: int, total: int, message: str):
            # Atualizar UI na thread principal
            self.after(0, lambda: self._update_progress(current, total, message))
        
        self._log("Iniciando processamento...")
        
        sucessos, falhas = process_all_combinations(
            self.gancho_folder,
            self.corpo_folder,
            self.cta_folder,
            self.output_folder,
            progress_callback
        )
        
        # Finalizar na thread principal
        self.after(0, lambda: self._finish_processing(sucessos, falhas))
    
    def _update_progress(self, current: int, total: int, message: str):
        """Atualiza a barra de progresso e status."""
        progress = current / total if total > 0 else 0
        self.progress_bar.set(progress)
        self.status_label.configure(text=f"[{current}/{total}] {message}")
        self._log(message)
    
    def _finish_processing(self, sucessos: int, falhas: int):
        """Finaliza o processamento."""
        self.processing = False
        self.process_button.configure(state="normal", text="INICIAR PROCESSAMENTO")
        self.progress_bar.set(1)
        
        total = sucessos + falhas
        self.status_label.configure(text=f"Concluído! {sucessos}/{total} vídeos gerados com sucesso.")
        self._log(f"\n{'='*50}")
        self._log(f"PROCESSAMENTO CONCLUÍDO!")
        self._log(f"Sucessos: {sucessos}")
        self._log(f"Falhas: {falhas}")
        self._log(f"{'='*50}\n")
        
        if falhas == 0:
            messagebox.showinfo(
                "Sucesso!",
                f"Todos os {sucessos} vídeos foram gerados com sucesso!\n\nSalvos em: {self.output_folder}"
            )
        else:
            messagebox.showwarning(
                "Concluído com erros",
                f"{sucessos} vídeos gerados com sucesso.\n{falhas} falhas.\n\nVerifique o log para mais detalhes."
            )


def run_app():
    """Inicia a aplicação."""
    app = ConcatenadorApp()
    app.mainloop()


if __name__ == "__main__":
    run_app()

