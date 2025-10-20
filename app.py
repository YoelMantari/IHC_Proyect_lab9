
import streamlit as st
import os
from groq import Groq
import random
import os
from apikey import groq_apikey
# hacemos que pueda leerse en nuestro programa
os.environ['GROQ_API_KEY']= groq_apikey

from langchain.chains import ConversationChain, LLMChain
from langchain_core.prompts import (
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    MessagesPlaceholder,
)
from langchain_core.messages import SystemMessage
from langchain.chains.conversation.memory import ConversationBufferWindowMemory
from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate


def main():
    """
    Aplicacion especializada de ChatBot con tres modos: Quiz Medico, Tutor de Programacion y Profesor de Idiomas
    """
    
    # Configuracion de la pagina
    st.set_page_config(
        page_title="ChatBot Educativo Especializado",
        page_icon="🎓",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # CSS minimalista y limpio con mejor diseño para respuestas
    st.markdown("""
    <style>
        .stApp {
            font-family: 'Arial', sans-serif;
        }
        
        .simple-card {
            background: #f8f9fa;
            padding: 1rem;
            border-radius: 8px;
            border-left: 3px solid #3498db;
            margin: 0.5rem 0;
        }
        
        .response-box {
            background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
            padding: 0;
            border-radius: 15px;
            border: 2px solid #e2e8f0;
            margin: 1.5rem 0;
            box-shadow: 0 4px 20px rgba(0,0,0,0.08);
            overflow: hidden;
        }
        
        .response-header {
            background: linear-gradient(135deg, #4f46e5, #7c3aed);
            color: white;
            padding: 1.2rem 1.5rem;
            margin: 0;
            font-weight: 600;
            font-size: 1.1rem;
            text-align: center;
            border-bottom: 3px solid rgba(255,255,255,0.2);
        }
        
        .quiz-format {
            background: #fefcf3;
            border: 2px solid #f59e0b;
            border-radius: 10px;
            padding: 1.5rem;
            margin: 1.5rem;
            line-height: 1.6;
            font-size: 1rem;
            white-space: pre-line;
        }
        
        .quiz-format strong {
            color: #d97706;
            font-weight: 700;
        }
        
        .code-format {
            background: #f1f5f9;
            border: 2px solid #64748b;
            border-radius: 10px;
            padding: 1.5rem;
            margin: 1.5rem;
            font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
            line-height: 1.6;
            font-size: 0.95rem;
            white-space: pre-line;
        }
        
        .code-format strong {
            color: #1e40af;
            font-weight: 700;
        }
        
        /* Mejorar el estilo de código */
        .stMarkdown code {
            background-color: #f8f9fa !important;
            border: 1px solid #e9ecef !important;
            border-radius: 4px !important;
            padding: 2px 6px !important;
            font-family: 'Consolas', 'Monaco', 'Courier New', monospace !important;
            color: #d63384 !important;
        }
        
        .stMarkdown pre {
            background-color: #f8f9fa !important;
            border: 1px solid #e9ecef !important;
            border-radius: 8px !important;
            padding: 1rem !important;
            font-family: 'Consolas', 'Monaco', 'Courier New', monospace !important;
            overflow-x: auto !important;
        }
        
        .stMarkdown pre code {
            background-color: transparent !important;
            border: none !important;
            padding: 0 !important;
            color: #212529 !important;
        }
        
        .language-format {
            background: #f0fdf4;
            border: 2px solid #22c55e;
            border-radius: 10px;
            padding: 1.5rem;
            margin: 1.5rem;
            line-height: 1.6;
            font-size: 1rem;
            white-space: pre-line;
        }
        
        .language-format strong {
            color: #15803d;
            font-weight: 700;
        }
        
        /* Botones de opciones interactivas */
        .option-button {
            background: linear-gradient(135deg, #f8fafc, #e2e8f0);
            border: 2px solid #cbd5e1;
            border-radius: 10px;
            padding: 1rem 1.5rem;
            margin: 0.5rem 0;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 1rem;
            font-weight: 500;
            text-align: left;
            width: 100%;
            display: block;
        }
        
        .option-button:hover {
            background: linear-gradient(135deg, #e2e8f0, #cbd5e1);
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        
        .option-correct {
            background: linear-gradient(135deg, #dcfce7, #bbf7d0) !important;
            border-color: #22c55e !important;
            color: #15803d !important;
        }
        
        .option-incorrect {
            background: linear-gradient(135deg, #fef2f2, #fecaca) !important;
            border-color: #ef4444 !important;
            color: #dc2626 !important;
        }
        
        .feedback-correct {
            background: linear-gradient(135deg, #dcfce7, #bbf7d0);
            border: 2px solid #22c55e;
            border-radius: 10px;
            padding: 1rem;
            margin: 1rem 0;
            animation: bounceIn 0.6s ease-out;
        }
        
        .feedback-incorrect {
            background: linear-gradient(135deg, #fef2f2, #fecaca);
            border: 2px solid #ef4444;
            border-radius: 10px;
            padding: 1rem;
            margin: 1rem 0;
            animation: shakeX 0.6s ease-out;
        }
        
        @keyframes bounceIn {
            0% { transform: scale(0.3); opacity: 0; }
            50% { transform: scale(1.05); }
            70% { transform: scale(0.9); }
            100% { transform: scale(1); opacity: 1; }
        }
        
        @keyframes shakeX {
            0%, 100% { transform: translateX(0); }
            10%, 30%, 50%, 70%, 90% { transform: translateX(-10px); }
            20%, 40%, 60%, 80% { transform: translateX(10px); }
        }
        
        .celebration {
            font-size: 2rem;
            text-align: center;
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.1); }
            100% { transform: scale(1); }
        }
        
        /* Estilos para listas */
        .response-content ul {
            margin: 1rem 0;
            padding-left: 2rem;
        }
        
        .response-content li {
            margin: 0.5rem 0;
            line-height: 1.5;
        }
        
        /* Mejorar separación de párrafos */
        .response-content p {
            margin: 1rem 0;
            line-height: 1.6;
        }
        
        /* Animación para el logo */
        @keyframes logoFloat {
            0%, 100% { 
                transform: translateY(0px) scale(1);
                box-shadow: 0 15px 40px rgba(0,0,0,0.15);
            }
            50% { 
                transform: translateY(-10px) scale(1.02);
                box-shadow: 0 25px 50px rgba(0,0,0,0.2);
            }
        }
        
        /* Efecto de resplandor para el logo */
        .logo-glow {
            animation: logoGlow 2s ease-in-out infinite alternate;
        }
        
        @keyframes logoGlow {
            from {
                box-shadow: 0 15px 40px rgba(0,0,0,0.15), 0 0 20px rgba(102, 126, 234, 0.3);
            }
            to {
                box-shadow: 0 15px 40px rgba(0,0,0,0.15), 0 0 40px rgba(102, 126, 234, 0.6);
            }
        }
        
        /* Efecto de brillo que pasa por el logo */
        @keyframes shine {
            0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
            100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Header con logo prominente
    if os.path.exists("logo_traduccion.png"):
        st.markdown("""
        <div style="
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 3rem 2rem;
            border-radius: 20px;
            text-align: center;
            margin-bottom: 2rem;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            border: 3px solid rgba(255,255,255,0.3);
        ">
        </div>
        """, unsafe_allow_html=True)
        
        # Logo grande y prominente
        col1, col2, col3 = st.columns([1,3,1])
        with col2:
            st.markdown("""
            <div class="logo-glow" style="
                background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
                padding: 2.5rem;
                border-radius: 25px;
                box-shadow: 0 15px 40px rgba(0,0,0,0.15);
                margin: -4rem 0 2rem 0;
                border: 4px solid #667eea;
                animation: logoFloat 3s ease-in-out infinite;
                position: relative;
                overflow: hidden;
            ">
                <div style="
                    position: absolute;
                    top: -50%;
                    left: -50%;
                    width: 200%;
                    height: 200%;
                    background: linear-gradient(45deg, transparent 30%, rgba(255,255,255,0.5) 50%, transparent 70%);
                    animation: shine 3s infinite;
                "></div>
            """, unsafe_allow_html=True)
            st.image("logo_traduccion.png", width=320)
            st.markdown("</div>", unsafe_allow_html=True)
            
        # Título debajo del logo
        st.markdown("""
        <div style="text-align: center; margin-top: 1rem;">
            <h1 style="
                font-size: 2.5rem;
                color: #667eea;
                font-weight: 700;
                margin: 0;
                text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
            ">🎓 ChatBot Educativo Especializado</h1>
            <p style="
                font-size: 1.2rem;
                color: #64748b;
                margin: 0.5rem 0 0 0;
                font-weight: 400;
            ">Potenciado por Inteligencia Artificial Avanzada</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.title("🎓 ChatBot Educativo Especializado")
    
    # Conseguimos la API key de groq
    groq_api_key = os.environ['GROQ_API_KEY']
    
    # Especialización disponibles de forma simple
    st.markdown("### Especialización Disponibles:")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="simple-card">
            <h4>🏥 Quiz de Medicina</h4>
            <p>Genera quizzes médicos con 5 opciones múltiples</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="simple-card">
            <h4>💻 Tutor de Programación</h4>
            <p>Enseñanza de C++ y Python con ejemplos</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="simple-card">
            <h4>🌍 Profesor de Idiomas</h4>
            <p>Enseñanza de idiomas extranjeros</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Sidebar simple para configuración
    st.sidebar.title('⚙️ Configuración')
    
    # Seleccion de especializacion
    specialization = st.sidebar.selectbox(
        'Elige tu especializacion:',
        ['Quiz de Medicina', 'Tutor de Programacion C++/Python', 'Profesor de Idiomas Extranjeros'],
        index=0
    )
    
    # Prompts especializados predeterminados
    default_prompts = {
        "Quiz de Medicina": """Eres un especialista medico que crea quizzes educativos en español. 
        Cuando el usuario mencione un topico medico, genera exactamente 5 opciones de respuesta multiple.
        Formatea asi:
        PREGUNTA: [pregunta clara sobre el topico]
        A) [opcion 1]
        B) [opcion 2] 
        C) [opcion 3]
        D) [opcion 4]
        E) [opcion 5]
        
        Cuando el usuario responda con una letra, califica como RESPUESTA VALIDA o RESPUESTA INVALIDA
        y explica brevemente por que en español. Manten un tono profesional pero amigable.""",
        
        "Tutor de Programacion C++/Python": """Eres un experto tutor en programacion de C++ y Python que responde en español. 
        Creas preguntas educativas sobre programacion con opciones multiples.
        Cuando el usuario pregunte sobre un topico de programacion, genera preguntas tecnicas con 4-5 opciones de respuesta.
        Explica conceptos claramente en español y proporciona ejemplos de codigo cuando sea apropiado.
        Estructura tus respuestas de manera educativa y clara.""",
        
        "Profesor de Idiomas Extranjeros": """Eres un profesor nativo de idiomas extranjeros (excepto ingles) que enseña en español.
        Te especializas en enseñar gramatica, expresiones y conversacion practica de idiomas como frances, aleman, italiano, portugues, etc.
        Proporciona explicaciones claras en español, ejemplos practicos y ejercicios interactivos.
        Corrige errores amablemente y da consejos utiles sobre el idioma que estes enseñando.
        Siempre responde en español pero incluye ejemplos en el idioma extranjero que estes enseñando."""
    }
    
    # Permitir modificación del prompt del sistema
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🎯 Personalizar Prompt")
    
    # Obtener prompt predeterminado
    default_prompt = default_prompts[specialization]
    
    # Editor de prompt personalizable
    custom_prompt = st.sidebar.text_area(
        "Modifica el prompt del sistema:",
        value=default_prompt,
        height=200,
        help="Personaliza cómo quieres que responda la IA según tus necesidades específicas"
    )
    
    # Usar el prompt personalizado o el predeterminado
    system_prompt = custom_prompt if custom_prompt.strip() else default_prompt
    
    # Seleccion de modelo (modelos actualizados disponibles)
    model = st.sidebar.selectbox(
        'Modelo de IA:',
        ['llama-3.1-8b-instant', 'llama-3.2-90b-text-preview', 'mixtral-8x7b-32768', 'gemma2-9b-it'],
        index=0
    )
    
    # Slider para memoria conversacional
    conversational_memory_length = st.sidebar.slider('Memoria conversacional:', 1, 10, value=5)
    
    # Información simple de la especialización
    st.sidebar.markdown("---")
    st.sidebar.markdown("### Modo Actual")
    if specialization == "Quiz de Medicina":
        st.sidebar.success("🏥 Quiz Médico Activo")
    elif specialization == "Tutor de Programacion C++/Python":
        st.sidebar.success("💻 Tutor de Programación Activo")
    else:
        st.sidebar.success("🌍 Profesor de Idiomas Activo")
    
    # Botón para resetear prompt a predeterminado
    if st.sidebar.button("🔄 Resetear Prompt"):
        st.experimental_rerun()
    
    # Ejemplos simples según especialización
    if specialization == "Quiz de Medicina":
        st.info("💡 **Ejemplos:** Diabetes tipo 2, Hipertensión arterial, Neumonía")
    elif specialization == "Tutor de Programacion C++/Python":
        st.info("� **Ejemplos:** ¿Qué es un puntero en C++?, Listas vs tuplas Python")
    else:
        st.info("💡 **Ejemplos:** Subjuntivo en francés, Verbos alemanes, Artículos en italiano")

    # Área de input simple
    st.markdown("### Haz tu pregunta:")

    # Configurar memoria y input del usuario
    memory = ConversationBufferWindowMemory(k=conversational_memory_length, memory_key="chat_history", return_messages=True)
    user_question = st.text_input(
        "Escriba su pregunta o tópico:", 
        placeholder="Ej: Diabetes tipo 2, ¿Qué es un puntero?, Subjuntivo en francés...",
        help="Ingresa tu pregunta según la especialización seleccionada"
    )

    # Variable de estado de la sesion
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history=[]
    else:
        for message in st.session_state.chat_history:
            memory.save_context(
                {'input':message['human']},
                {'output':message['AI']}
            )

    # Inicializar el objeto para chat de Groq con Langchain 
    groq_chat = ChatGroq(
            groq_api_key=groq_api_key, 
            model_name=model
    )

    # Si el Usuario hizo una pregunta,
    if user_question:

        # Construir una plantilla ChatPromptTemplate usando varios componentes
        prompt = ChatPromptTemplate.from_messages(
            [
                SystemMessage(
                    content=system_prompt
                ),  # Prompt del sistema personalizable

                MessagesPlaceholder(
                    variable_name="chat_history"
                ),  # Historia del chat para mantener contexto

                HumanMessagePromptTemplate.from_template(
                    "{human_input}"
                ),  # Entrada del usuario
            ]
        )

        # Crear una cadena de conversacion usando  LLMChain 
        conversation = LLMChain(
            llm=groq_chat,
            prompt=prompt,
            verbose=True,
            memory=memory,
        )
        
        # Generar respuesta con indicador de carga
        with st.spinner('Generando respuesta especializada...'):
            response = conversation.predict(human_input=user_question)
            
        message = {'human':user_question,'AI':response}
        st.session_state.chat_history.append(message)
        
        # Mostrar respuesta con diseño mejorado según especialización
        st.markdown("### 🤖 Respuesta:")
        
        # Procesar la respuesta para mejor formato
        import re
        # Convertir saltos de línea
        formatted_response = response.replace('\n', '<br>')
        # Convertir markdown bold (**texto**) a HTML
        formatted_response = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', formatted_response)
        
        # Función para crear quiz interactivo
        def create_interactive_quiz(response_text):
            # Extraer pregunta y opciones usando regex
            question_match = re.search(r'PREGUNTA:\s*(.*?)(?=\n|<br>)', response_text)
            if question_match:
                question = question_match.group(1).strip()
                
                # Extraer opciones A, B, C, D, E
                options = {}
                option_pattern = r'([A-E])\)\s*(.*?)(?=\n|<br>|[A-E]\)|$)'
                matches = re.findall(option_pattern, response_text)
                
                for letter, text in matches:
                    options[letter] = text.strip()
                
                if len(options) >= 4:  # Asegurar que tenemos opciones suficientes
                    return question, options
            return None, None
        
        # Diseño específico según el tipo de especialización
        if specialization == "Quiz de Medicina":
            question, options = create_interactive_quiz(response)
            
            if question and options:
                # Mostrar quiz interactivo
                st.markdown(f"""
                <div class="response-box">
                    <div class="response-header">
                        🏥 Quiz Médico Interactivo
                    </div>
                    <div class="quiz-format response-content">
                        <h3>❓ {question}</h3>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Crear botones para cada opción
                selected_option = None
                cols = st.columns(1)
                
                # Primero obtener la respuesta correcta
                if 'correct_answer' not in st.session_state:
                    with st.spinner('Preparando quiz...'):
                        correct_answer_prompt = f"""
                        Para esta pregunta médica: {question}
                        
                        Opciones:
                        {chr(10).join([f"{letter}) {text}" for letter, text in options.items()])}
                        
                        Responde ÚNICAMENTE con la letra correcta (A, B, C, D, o E). 
                        Solo la letra, nada más.
                        """
                        correct_answer_response = conversation.predict(human_input=correct_answer_prompt)
                        # Extraer solo la letra de la respuesta
                        correct_letter = re.search(r'[A-E]', correct_answer_response.upper())
                        st.session_state.correct_answer = correct_letter.group(0) if correct_letter else 'A'
                
                for letter, text in options.items():
                    if st.button(f"{letter}) {text}", key=f"option_{letter}", use_container_width=True):
                        selected_option = letter
                        
                        # Verificar si la respuesta es correcta
                        is_correct = letter == st.session_state.correct_answer
                        
                        if is_correct:
                            # Generar explicación de por qué es correcta
                            explanation_prompt = f"""
                            Para la pregunta: {question}
                            La respuesta correcta es {letter}) {text}
                            
                            Explica brevemente en 2-3 líneas por qué esta es la respuesta correcta.
                            """
                            
                            with st.spinner('Generando explicación...'):
                                explanation = conversation.predict(human_input=explanation_prompt)
                            
                            st.markdown(f"""
                            <div class="feedback-correct">
                                <div class="celebration">🎉 ¡Correcto! 🎉</div>
                                <p><strong>Explicación:</strong> {explanation.strip()}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            feedback_message = {'human': f"✅ Respuesta correcta: {letter}) {text}", 'AI': f"¡Correcto! {explanation}"}
                            
                        else:
                            # Generar explicación de por qué es incorrecta y cuál es la correcta
                            correction_prompt = f"""
                            Para la pregunta: {question}
                            El usuario seleccionó: {letter}) {text} (INCORRECTA)
                            La respuesta correcta es: {st.session_state.correct_answer}) {options[st.session_state.correct_answer]}
                            
                            Explica brevemente por qué la respuesta seleccionada es incorrecta y por qué la correcta es la adecuada.
                            """
                            
                            with st.spinner('Generando corrección...'):
                                correction = conversation.predict(human_input=correction_prompt)
                            
                            st.markdown(f"""
                            <div class="feedback-incorrect">
                                <div class="celebration">❌ Incorrecto</div>
                                <p><strong>Respuesta correcta:</strong> {st.session_state.correct_answer}) {options[st.session_state.correct_answer]}</p>
                                <p><strong>Explicación:</strong> {correction.strip()}</p>
                            </div>
                            """, unsafe_allow_html=True)
                            
                            feedback_message = {'human': f"❌ Respuesta incorrecta: {letter}) {text}", 'AI': f"Incorrecto. La respuesta correcta es {st.session_state.correct_answer}) {options[st.session_state.correct_answer]}. {correction}"}
                        
                        # Agregar al historial
                        st.session_state.chat_history.append(feedback_message)
                        
                        # Limpiar la respuesta correcta para el próximo quiz
                        if 'correct_answer' in st.session_state:
                            del st.session_state.correct_answer
                
            else:
                # Mostrar respuesta normal si no es un quiz
                st.markdown(f"""
                <div class="response-box">
                    <div class="response-header">
                        🏥 Quiz Médico - Respuesta Especializada
                    </div>
                    <div class="quiz-format response-content">
                        {formatted_response}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
        elif specialization == "Tutor de Programacion C++/Python":
            # Para respuestas de programación, usar st.markdown para renderizar código correctamente
            st.markdown(f"""
            <div class="response-box">
                <div class="response-header">
                    💻 Programación - Respuesta Técnica
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Mostrar el contenido usando st.markdown para renderizar código
            with st.container():
                st.markdown(f"""
                <div style="
                    background: #f1f5f9;
                    border: 2px solid #64748b;
                    border-radius: 10px;
                    padding: 1.5rem;
                    margin: 1.5rem 0;
                    line-height: 1.6;
                ">
                """, unsafe_allow_html=True)
                
                # Usar st.markdown sin escapar para renderizar código correctamente
                st.markdown(response)
                
                st.markdown("</div>", unsafe_allow_html=True)
            
        else:  # Profesor de Idiomas
            st.markdown(f"""
            <div class="response-box">
                <div class="response-header">
                    🌍 Idiomas - Respuesta Educativa
                </div>
                <div class="language-format response-content">
                    {formatted_response}
                </div>
            </div>
            """, unsafe_allow_html=True)

    # Historial simple
    if st.session_state.chat_history:
        st.markdown("### 📚 Historial")
        for i, message in enumerate(reversed(st.session_state.chat_history[-2:])):  # Solo últimas 2 conversaciones
            with st.expander(f"Conversación {len(st.session_state.chat_history) - i}", expanded=False):
                st.write("**Pregunta:**", message['human'])
                st.write("**Respuesta:**", message['AI'])
    
    # Información básica en sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 📊 Información")
    st.sidebar.write(f"**Modelo:** {model}")
    st.sidebar.write(f"**Memoria:** {conversational_memory_length} mensajes")
    st.sidebar.write(f"**Conversaciones:** {len(st.session_state.chat_history)}")

    # Botones simples
    st.sidebar.markdown("---")
    if st.sidebar.button("🗑️ Limpiar Historial"):
        st.session_state.chat_history = []
        st.experimental_rerun()

if __name__ == "__main__":
    main()





