### Instalar un entorno virtual Python con conda

Para instalar miniconda, podemos seguir la instrucciones en
[la página web de la distribución](https://www.anaconda.com/docs/getting-started/miniconda/install/overview)

Para:

- Crear nuestro entorno virtual usaremos el fichero `requirements.yml` que
  se encuentra en este mismo directoriorio:

  ```zsh
  conda env create --prefix=./nom-del-entorn --file=requirements.yml
  ```

- Activar el entorno virtual creado con la instrucción anterior:

  ```zsh
  conda activate ./nom-del-entorn
  ```

- Desactivar el mismo entorno:
  ```zsh
  conda deactivate
  ```
- Eliminar el entorno virtual creado con la primera instrucción:
  ```zsh
  conda remove --prefix=./nom-del-entorn --all
  ```
