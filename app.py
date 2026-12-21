# -*- coding: utf-8 -*-
"""كاشف الأعطال البسيطة للأجهزة — نموذج تعليمي بقواعد واضحة وآمنة."""

DEVICE_SYMPTOMS = {
    "حاسوب": [
        ("no_power", "لا يعمل عند الضغط على زر التشغيل"),
        ("slow", "يعمل ببطء ملحوظ"),
        ("overheat", "يسخن أكثر من المعتاد"),
        ("no_internet", "لا يتصل بالإنترنت"),
        ("no_sound", "لا يصدر صوتاً"),
    ],
    "مروحة": [
        ("no_power", "لا تعمل عند تشغيلها"),
        ("slow", "تدور ببطء"),
        ("noise", "تصدر صوتاً غير معتاد"),
        ("overheat", "تسخن أو تظهر رائحة احتراق"),
    ],
    "طابعة": [
        ("no_power", "لا تعمل عند تشغيلها"),
        ("paper_jam", "تظهر رسالة انحشار الورق"),
        ("no_print", "لا تطبع رغم إرسال المهمة"),
        ("poor_print", "جودة الطباعة ضعيفة"),
        ("no_connection", "لا تتصل بالحاسوب أو الشبكة"),
    ],
}

# القواعد مرتبة بحسب التحديد؛ كل قاعدة تربط أعراضاً مرصودة باحتمال أولي.
RULES = {
    "حاسوب": [
        ({"no_power"}, "قد تكون المشكلة في مصدر الطاقة أو الشاحن أو التوصيل.", "تحقق بصرياً من إحكام توصيل الشاحن ومقبس سليم. جرّب الشاحن الأصلي المتوافق فقط؛ لا تفتح الجهاز."),
        ({"slow"}, "قد يكون الحمل على البرامج مرتفعاً أو مساحة التخزين منخفضة.", "أغلق البرامج غير المستخدمة، واحفظ عملك ثم أعد التشغيل. افحص المساحة من إعدادات النظام."),
        ({"overheat"}, "قد تكون فتحات التهوية مسدودة أو التهوية حول الجهاز غير كافية.", "أوقف الاستخدام مؤقتاً، وضعه على سطح صلب جيد التهوية واتركه يبرد. لا تدخل أدوات في الفتحات."),
        ({"no_internet"}, "قد يكون الاتصال اللاسلكي أو جهاز الشبكة غير متاح.", "تحقق من تشغيل Wi‑Fi، ثم أعد تشغيل الراوتر بالطريقة المعتادة وتأكد من اتصال جهاز آخر."),
        ({"no_sound"}, "قد يكون مستوى الصوت منخفضاً أو جهاز الإخراج غير محدد.", "ارفع الصوت وتحقق من كتمه واختيار مكبر الصوت الصحيح من إعدادات الصوت."),
    ],
    "مروحة": [
        ({"overheat"}, "الحرارة أو رائحة الاحتراق قد تشير إلى عطل كهربائي أو ميكانيكي.", "أوقفها وافصلها من المقبس إذا كان ذلك آمناً. لا تعاود تشغيلها ولا تفتحها؛ اطلب فني صيانة."),
        ({"no_power"}, "قد يكون المقبس أو التوصيل أو مفتاح التشغيل سبباً بسيطاً.", "أوقف المحاولة إذا ظهر تلف أو شرر. وإلا تحقق بصرياً من التوصيل والمقبس دون لمس أسلاك مكشوفة؛ صيانة الفني عند استمرار المشكلة."),
        ({"slow"}, "قد يعيق الغبار الخارجي حركة الهواء أو قد يلزم فحص فني.", "أوقفها وافصلها قبل تنظيف الغبار الخارجي بقطعة جافة من الهيكل فقط. لا تفتح الشبك أو تلمس الشفرات الداخلية."),
        ({"noise"}, "قد يصدر الصوت عن اهتزاز أو جزء مرتخٍ، ويحتاج تحديده إلى فحص.", "أوقفها إذا كان الصوت شديداً أو مصحوباً باهتزاز. افحص ثباتها من الخارج فقط، ولا تفكها."),
    ],
    "طابعة": [
        ({"paper_jam"}, "قد يكون الورق منحرفاً أو غير مناسب أو عالقاً في مسار الطباعة.", "ألغِ المهمة واتبع دليل الطابعة لإزالة الورق الظاهر فقط بعد إيقافها. لا تسحب بقوة ولا تدخل أدوات."),
        ({"no_power"}, "قد يكون التوصيل أو المقبس غير مناسب أو قد تحتاج الطابعة إلى فحص.", "تحقق بصرياً من كابل الطاقة والمقبس. إذا كان الكابل تالفاً فلا تستخدمه، ولا تفتح الطابعة."),
        ({"no_print"}, "قد تكون المهمة معلقة أو الطابعة غير محددة كطابعة افتراضية.", "تحقق من الورق والحبر/الخرطوشة بحسب مؤشر الجهاز، وأعد إرسال صفحة اختبار من إعدادات الطباعة."),
        ({"poor_print"}, "قد يلزم تنظيف رأس الطباعة أو استبدال مستهلك الطباعة.", "شغّل أداة التنظيف أو المحاذاة المدمجة في برنامج الطابعة، وتحقق من مستوى الحبر والورق."),
        ({"no_connection"}, "قد يكون كابل البيانات أو إعداد الاتصال غير صحيح.", "تحقق من توصيل كابل البيانات من الخارج أو من اتصال الشبكة، ثم أعد تشغيل الطابعة والحاسوب."),
    ],
}

ELECTRICAL_WARNING_SYMPTOMS = {"spark", "burning_smell", "exposed_wire"}


def diagnose(device, symptoms):
    """يعيد نتائج تعليمية مرتبة؛ لا يشخّص عتاداً ولا يستبدل الفني."""
    selected = set(symptoms)
    if not selected:
        return [{"fault": "لا توجد أعراض محددة.", "advice": "حدد عرضاً واحداً على الأقل للحصول على اقتراح عام."}]
    results = []
    if selected & ELECTRICAL_WARNING_SYMPTOMS:
        results.append({
            "fault": "خطر كهربائي ظاهر محتمل.",
            "advice": "لا تلمس الجهاز أو الأسلاك. افصل الطاقة من القاطع/المقبس فقط إذا أمكن ذلك بأمان، وابتعد عنه واستعن بفني مؤهل. لا تعاود تشغيله.",
        })
    for required, fault, advice in RULES.get(device, []):
        if required <= selected:
            results.append({"fault": fault, "advice": advice})
    if not results:
        results.append({
            "fault": "لا توجد قاعدة مطابقة للأعراض المحددة.",
            "advice": "راجع دليل الشركة المصنّعة أو اطلب فحصاً من فني مؤهل. لا تفك الجهاز ولا تنفذ إصلاحاً كهربائياً.",
        })
    return results


def main():
    # استيراد Tkinter داخل نقطة التشغيل حتى تبقى قواعد التشخيص قابلة للاختبار
    # في بيئات بايثون التي لا تتضمن واجهة Tk.
    import tkinter as tk
    from tkinter import ttk, messagebox

    root = tk.Tk()
    root.title("كاشف الأعطال البسيطة للأجهزة")
    root.geometry("760x650")
    root.minsize(620, 560)
    root.configure(bg="#f4f7fb")
    style = ttk.Style(root)
    style.configure("TLabel", font=("Arial", 11))
    style.configure("Title.TLabel", font=("Arial", 20, "bold"), foreground="#16324f")
    style.configure("TButton", font=("Arial", 11))

    container = ttk.Frame(root, padding=22)
    container.pack(fill="both", expand=True)
    ttk.Label(container, text="كاشف الأعطال البسيطة للأجهزة", style="Title.TLabel").pack(anchor="e", pady=(0, 5))
    ttk.Label(container, text="نظام خبير تعليمي يعتمد قواعد معلنة؛ النتائج احتمالات وليست تشخيصاً مؤكداً.", wraplength=690).pack(anchor="e", pady=(0, 15))

    selection = ttk.Frame(container)
    selection.pack(fill="x", pady=5)
    ttk.Label(selection, text="نوع الجهاز:").pack(side="right", padx=(8, 0))
    device_var = tk.StringVar(value="حاسوب")
    device_box = ttk.Combobox(selection, textvariable=device_var, values=list(DEVICE_SYMPTOMS), state="readonly", width=22, justify="right")
    device_box.pack(side="right")

    ttk.Label(container, text="حدد الأعراض التي تلاحظها:").pack(anchor="e", pady=(12, 5))
    symptoms_frame = ttk.Frame(container)
    symptoms_frame.pack(fill="x", anchor="e")
    symptom_vars = {}

    def refresh_symptoms(*_):
        for child in symptoms_frame.winfo_children():
            child.destroy()
        symptom_vars.clear()
        for key, label in DEVICE_SYMPTOMS[device_var.get()]:
            var = tk.BooleanVar(value=False)
            symptom_vars[key] = var
            ttk.Checkbutton(symptoms_frame, text=label, variable=var).pack(anchor="e", pady=3)

    device_box.bind("<<ComboboxSelected>>", refresh_symptoms)
    refresh_symptoms()

    ttk.Label(container, text="نتيجة القواعد:").pack(anchor="e", pady=(15, 5))
    output = tk.Text(container, height=14, wrap="word", font=("Arial", 11), padx=10, pady=8, state="disabled", bg="white")
    output.pack(fill="both", expand=True)
    output.tag_configure("right", justify="right", spacing3=5)

    def show_result():
        chosen = [key for key, var in symptom_vars.items() if var.get()]
        results = diagnose(device_var.get(), chosen)
        text = ""
        for index, item in enumerate(results, 1):
            text += f"الاحتمال {index}: {item['fault']}\nاقتراح آمن: {item['advice']}\n\n"
        text += "تنبيه: هذه اقتراحات أولية عامة. أوقف الاستخدام عند وجود خطر، واستعن بفني مؤهل عند استمرار العطل."
        output.configure(state="normal")
        output.delete("1.0", "end")
        output.insert("1.0", text, "right")
        output.configure(state="disabled")

    ttk.Button(container, text="حلّل الأعراض", command=show_result).pack(anchor="center", pady=12)
    ttk.Label(container, text="السلامة أولاً: لا تفتح الأجهزة ولا تلمس أجزاء داخلية أو أسلاكاً مكشوفة.", wraplength=690, foreground="#9b1c1c").pack(anchor="e")
    root.mainloop()


if __name__ == "__main__":
    main()
