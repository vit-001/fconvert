import ezdxf
from ezdxf import colors
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os


class DXFParser:
    def __init__(self):
        self.doc = None
        self.filename = None

    def load_file(self, filename):
        """Загрузка DXF файла"""
        try:
            self.doc = ezdxf.readfile(filename)
            self.filename = filename
            return True
        except Exception as e:
            raise Exception(f"Ошибка загрузки файла: {e}")

    def get_basic_info(self):
        """Получение базовой информации о файле"""
        if not self.doc:
            return None

        info = {
            'filename': os.path.basename(self.filename),
            'dxf_version': self.doc.dxfversion,
            'layers_count': len(self.doc.layers),
            'entities_count': len(self.doc.entities),
            'blocks_count': len(self.doc.blocks)
        }
        return info

    def get_layers_info(self):
        """Информация о слоях"""
        if not self.doc:
            return []

        layers = []
        for layer in self.doc.layers:
            layers.append({
                'name': layer.dxf.name,
                'color': colors.int2rgb(layer.dxf.color),
                'line_type': layer.dxf.linetype,
                # 'is_visible': not layer.dxf.is_off
            })
        return layers

    def get_entities_info(self):
        """Информация о примитивах (сущностях)"""
        if not self.doc:
            return []

        entities = []
        for entity in self.doc.entities:
            print(entity)
            entity_info = {
                'type': entity.dxftype(),
                'layer': entity.dxf.layer,
                'color': entity.dxf.color if hasattr(entity.dxf, 'color') else 'ByLayer'
            }

            # Добавляем специфическую информацию для разных типов примитивов
            if entity.dxftype() == 'LINE':
                entity_info.update({
                    'start_point': entity.dxf.start,
                    'end_point': entity.dxf.end
                })
            elif entity.dxf.type == 'CIRCLE':
                entity_info.update({
                    'center': entity.dxf.center,
                    'radius': entity.dxf.radius
                })
            elif entity.dxf.type == 'ARC':
                entity_info.update({
                    'center': entity.dxf.center,
                    'radius': entity.dxf.radius,
                    'start_angle': entity.dxf.start_angle,
                    'end_angle': entity.dxf.end_angle
                })
            elif entity.dxf.type == 'LWPOLYLINE':
                entity_info.update({
                    'points_count': len(entity),
                    'is_closed': entity.closed
                })
            elif entity.dxf.type == 'TEXT':
                entity_info.update({
                    'text': entity.dxf.text,
                    'insert_point': entity.dxf.insert
                })

            entities.append(entity_info)

        return entities

    def get_blocks_info(self):
        """Информация о блоках"""
        if not self.doc:
            return []

        blocks = []
        for block in self.doc.blocks:
            blocks.append({
                'name': block.name,
                'entities_count': len(block),
                'is_anonymous': block.is_anonymous,
                'is_layout_block': block.is_layout_block
            })
        return blocks

    def export_to_text(self, output_file):
        """Экспорт информации в текстовый файл"""
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(f"=== Анализ DXF файла ===\n")
                f.write(f"Файл: {self.filename}\n\n")

                # Базовая информация
                basic_info = self.get_basic_info()
                f.write("БАЗОВАЯ ИНФОРМАЦИЯ:\n")
                for key, value in basic_info.items():
                    f.write(f"  {key}: {value}\n")
                f.write("\n")

                # Информация о слоях
                layers = self.get_layers_info()
                f.write(f"СЛОИ ({len(layers)}):\n")
                for layer in layers:
                    f.write(f"  Имя: {layer['name']}, Цвет: {layer['color']}, "
                            f"Тип линии: {layer['line_type']}\n"
                            # f", Видимый: {layer['is_visible']}\n"
                    )
                f.write("\n")

                # Информация о примитивах
                entities = self.get_entities_info()
                f.write(f"ПРИМИТИВЫ ({len(entities)}):\n")
                for entity in entities:
                    f.write(f"  Тип: {entity['type']}, Слой: {entity['layer']}, "
                            f"Цвет: {entity['color']}\n")
                f.write("\n")

                # Информация о блоках
                blocks = self.get_blocks_info()
                f.write(f"БЛОКИ ({len(blocks)}):\n")
                for block in blocks:
                    f.write(f"  Имя: {block['name']}, Примитивов: {block['entities_count']}, "
                            f"Анонимный: {block['is_anonymous']}\n")

            return True
        except Exception as e:
            raise Exception(f"Ошибка экспорта: {e}")


class DXFParserNew:
    def __init__(self):
        self.doc = None
        self.filename = None

    def load_file(self, filename):
        """Загрузка DXF файла"""
        try:
            self.doc = ezdxf.readfile(filename)
            self.filename = filename
            return True
        except Exception as e:
            raise Exception(f"Ошибка загрузки файла: {e}")

    def get_basic_info(self):
        """Получение базовой информации о файле"""
        if not self.doc:
            return None

        info = {
            'filename': os.path.basename(self.filename),
            'dxf_version': self.doc.dxfversion,
            'layers_count': len(self.doc.layers),
            'entities_count': len(self.doc.entities),
            'blocks_count': len(self.doc.blocks)
        }
        return info

    def get_layers_info(self):
        """Информация о слоях"""
        if not self.doc:
            return []

        layers = []
        for layer in self.doc.layers:
            layers.append({
                'name': layer.dxf.name,
                'color': colors.int2rgb(layer.dxf.color),
                'line_type': layer.dxf.linetype,
                # 'is_visible': not layer.dxf.is_off
            })
        return layers

    def get_entities_info(self):
        """Информация о примитивах (сущностях)"""
        if not self.doc:
            return []

        entities = []
        # for entity in self.doc.entities:
        #     print(entity)
        #     entity_info = {
        #         'type': entity.dxftype(),
        #         'layer': entity.dxf.layer,
        #         'color': entity.dxf.color if hasattr(entity.dxf, 'color') else 'ByLayer'
        #     }
        #
        #     # Добавляем специфическую информацию для разных типов примитивов
        #     if entity.dxftype() == 'LINE':
        #         entity_info.update({
        #             'start_point': entity.dxf.start,
        #             'end_point': entity.dxf.end
        #         })
        #     elif entity.dxf.type == 'CIRCLE':
        #         entity_info.update({
        #             'center': entity.dxf.center,
        #             'radius': entity.dxf.radius
        #         })
        #     elif entity.dxf.type == 'ARC':
        #         entity_info.update({
        #             'center': entity.dxf.center,
        #             'radius': entity.dxf.radius,
        #             'start_angle': entity.dxf.start_angle,
        #             'end_angle': entity.dxf.end_angle
        #         })
        #     elif entity.dxf.type == 'LWPOLYLINE':
        #         entity_info.update({
        #             'points_count': len(entity),
        #             'is_closed': entity.closed
        #         })
        #     elif entity.dxf.type == 'TEXT':
        #         entity_info.update({
        #             'text': entity.dxf.text,
        #             'insert_point': entity.dxf.insert
        #         })
        #
        #     entities.append(entity_info)

        return entities

    def get_blocks_info(self):
        """Информация о блоках"""
        if not self.doc:
            return []

        blocks = []
        # for block in self.doc.blocks:
        #     blocks.append({
        #         'name': block.name,
        #         'entities_count': len(block),
        #         'is_anonymous': block.is_anonymous,
        #         'is_layout_block': block.is_layout_block
        #     })
        return blocks

    def export_to_text(self, output_file):
        """Экспорт информации в текстовый файл"""
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(f"=== Анализ DXF файла ===\n")
                f.write(f"Файл: {self.filename}\n\n")

                # Базовая информация
                basic_info = self.get_basic_info()
                f.write("БАЗОВАЯ ИНФОРМАЦИЯ:\n")
                for key, value in basic_info.items():
                    f.write(f"  {key}: {value}\n")
                f.write("\n")

                # Информация о слоях
                layers = self.get_layers_info()
                f.write(f"СЛОИ ({len(layers)}):\n")
                for layer in layers:
                    f.write(f"  Имя: {layer['name']}, Цвет: {layer['color']}, "
                            f"Тип линии: {layer['line_type']}\n"
                            # f", Видимый: {layer['is_visible']}\n"
                    )
                f.write("\n")

                # Информация о примитивах
                entities = self.get_entities_info()
                f.write(f"ПРИМИТИВЫ ({len(entities)}):\n")
                for entity in entities:
                    f.write(f"  Тип: {entity['type']}, Слой: {entity['layer']}, "
                            f"Цвет: {entity['color']}\n")
                f.write("\n")

                # Информация о блоках
                blocks = self.get_blocks_info()
                f.write(f"БЛОКИ ({len(blocks)}):\n")
                for block in blocks:
                    f.write(f"  Имя: {block['name']}, Примитивов: {block['entities_count']}, "
                            f"Анонимный: {block['is_anonymous']}\n")

            return True
        except Exception as e:
            raise Exception(f"Ошибка экспорта: {e}")


class DXFViewerApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.parser = DXFParserNew()

        # Настройка главного окна
        self.title("DXF Parser")
        self.geometry("800x600")

        self.create_widgets()

    def create_widgets(self):
        # Фрейм для кнопок
        button_frame = tk.Frame(self)
        button_frame.pack(pady=10, fill=tk.X)

        # Кнопка загрузки файла
        self.load_btn = tk.Button(
            button_frame,
            text="Загрузить DXF файл",
            command=self.load_dxf_file,
            width=20,
            height=2
        )
        self.load_btn.pack(side=tk.LEFT, padx=5)

        # Кнопка экспорта
        self.export_btn = tk.Button(
            button_frame,
            text="Экспорт в текст",
            command=self.export_data,
            width=15,
            height=2,
            state=tk.DISABLED
        )
        self.export_btn.pack(side=tk.LEFT, padx=5)

        # Кнопка очистки
        self.clear_btn = tk.Button(
            button_frame,
            text="Очистить",
            command=self.clear_data,
            width=10,
            height=2
        )
        self.clear_btn.pack(side=tk.LEFT, padx=5)

        # Notebook для вкладок
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Вкладка с общей информацией
        self.info_frame = tk.Frame(self.notebook)
        self.notebook.add(self.info_frame, text="Общая информация")

        # Вкладка со слоями
        self.layers_frame = tk.Frame(self.notebook)
        self.notebook.add(self.layers_frame, text="Слои")

        # Вкладка с примитивами
        self.entities_frame = tk.Frame(self.notebook)
        self.notebook.add(self.entities_frame, text="Примитивы")

        # Вкладка с блоками
        self.blocks_frame = tk.Frame(self.notebook)
        self.notebook.add(self.blocks_frame, text="Блоки")

        # Текстовые поля для каждой вкладки
        self.create_text_widgets()

    def create_text_widgets(self):
        # Общая информация
        self.info_text = tk.Text(self.info_frame, wrap=tk.WORD)
        info_scrollbar = tk.Scrollbar(self.info_frame, command=self.info_text.yview)
        self.info_text.config(yscrollcommand=info_scrollbar.set)
        self.info_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        info_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Слои
        self.layers_text = tk.Text(self.layers_frame, wrap=tk.WORD)
        layers_scrollbar = tk.Scrollbar(self.layers_frame, command=self.layers_text.yview)
        self.layers_text.config(yscrollcommand=layers_scrollbar.set)
        self.layers_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        layers_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Примитивы
        self.entities_text = tk.Text(self.entities_frame, wrap=tk.WORD)
        entities_scrollbar = tk.Scrollbar(self.entities_frame, command=self.entities_text.yview)
        self.entities_text.config(yscrollcommand=entities_scrollbar.set)
        self.entities_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        entities_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Блоки
        self.blocks_text = tk.Text(self.blocks_frame, wrap=tk.WORD)
        blocks_scrollbar = tk.Scrollbar(self.blocks_frame, command=self.blocks_text.yview)
        self.blocks_text.config(yscrollcommand=blocks_scrollbar.set)
        self.blocks_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        blocks_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def load_dxf_file(self):
        """Загрузка DXF файла"""
        filename = filedialog.askopenfilename(
            title="Выберите DXF файл",
            filetypes=[("DXF files", "*.dxf"), ("All files", "*.*")]
        )

        if filename:
            try:
                self.parser.load_file(filename)
                self.display_file_info()
                self.export_btn.config(state=tk.NORMAL)
                messagebox.showinfo("Успех", "Файл успешно загружен!")
            except Exception as e:
                messagebox.showerror("Ошибка", str(e))

    def display_file_info(self):
        """Отображение информации о файле"""
        # Общая информация
        basic_info = self.parser.get_basic_info()
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(tk.END, "=== ОБЩАЯ ИНФОРМАЦИЯ ===\n\n")
        for key, value in basic_info.items():
            self.info_text.insert(tk.END, f"{key}: {value}\n")

        # Информация о слоях
        layers = self.parser.get_layers_info()
        self.layers_text.delete(1.0, tk.END)
        self.layers_text.insert(tk.END, f"=== СЛОИ ({len(layers)}) ===\n\n")
        for layer in layers:
            self.layers_text.insert(tk.END,
                                    f"Имя: {layer['name']}\n"
                                    f"  Цвет: {layer['color']}\n"
                                    f"  Тип линии: {layer['line_type']}\n\n"
                                    # f"  Видимый: {layer['is_visible']}\n\n"
                                    )

        # Информация о примитивах
        entities = self.parser.get_entities_info()
        self.entities_text.delete(1.0, tk.END)
        self.entities_text.insert(tk.END, f"=== ПРИМИТИВЫ ({len(entities)}) ===\n\n")
        for entity in entities[:100]:  # Показываем первые 100 для производительности
            print(entity)
            self.entities_text.insert(tk.END,
                                      f"Тип: {entity['type']}\n"
                                      f"  Слой: {entity['layer']}\n"
                                      f"  Цвет: {entity['color']}\n"
                                      )
            # Добавляем специфическую информацию
            if 'start_point' in entity:
                self.entities_text.insert(tk.END, f"  Начало: {entity['start_point']}\n")
                self.entities_text.insert(tk.END, f"  Конец: {entity['end_point']}\n")
            elif 'center' in entity:
                self.entities_text.insert(tk.END, f"  Центр: {entity['center']}\n")
                if 'radius' in entity:
                    self.entities_text.insert(tk.END, f"  Радиус: {entity['radius']}\n")
            self.entities_text.insert(tk.END, "\n")

        # Информация о блоках
        blocks = self.parser.get_blocks_info()
        self.blocks_text.delete(1.0, tk.END)
        self.blocks_text.insert(tk.END, f"=== БЛОКИ ({len(blocks)}) ===\n\n")
        for block in blocks:
            self.blocks_text.insert(tk.END,
                                    f"Имя: {block['name']}\n"
                                    f"  Примитивов: {block['entities_count']}\n"
                                    f"  Анонимный: {block['is_anonymous']}\n"
                                    f"  Блок компоновки: {block['is_layout_block']}\n\n"
                                    )

    def export_data(self):
        """Экспорт данных в текстовый файл"""
        if not self.parser.doc:
            messagebox.showwarning("Предупреждение", "Сначала загрузите DXF файл!")
            return

        output_file = filedialog.asksaveasfilename(
            title="Сохранить как",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )

        if output_file:
            try:
                self.parser.export_to_text(output_file)
                messagebox.showinfo("Успех", f"Данные экспортированы в:\n{output_file}")
            except Exception as e:
                messagebox.showerror("Ошибка", str(e))

    def clear_data(self):
        """Очистка всех данных"""
        self.parser = DXFParserNew()
        self.info_text.delete(1.0, tk.END)
        self.layers_text.delete(1.0, tk.END)
        self.entities_text.delete(1.0, tk.END)
        self.blocks_text.delete(1.0, tk.END)
        self.export_btn.config(state=tk.DISABLED)


def main():
    app = DXFViewerApp()
    app.mainloop()


if __name__ == "__main__":
    main()