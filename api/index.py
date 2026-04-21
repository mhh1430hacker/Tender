from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/generate-tender', methods=['POST'])
def generate_tender():
    data = request.json
    project_name = data.get('projectName', 'مشروع غير محدد')
    company_name = data.get('companyName', 'شركة المقاولات')
    budget = data.get('budget', '0')
    
    # هنا يمكنك لاحقاً ربط الكود بنموذج ذكاء اصطناعي حقيقي لإنتاج نصوص معقدة
    # حالياً نولد هيكلاً هندسياً وقانونياً صارماً ومؤتمتاً
    
    technical_proposal = f"""
    مقدمة العرض الفني:
    بناءً على كراسة الشروط والمواصفات الخاصة بـ ({project_name})، تتقدم {company_name} بكامل استعداداتها الفنية واللوجستية لتنفيذ المشروع وفق أعلى معايير الجودة المعتمدة.
    
    1. المنهجية وخطة العمل:
    - سيتم تخصيص فريق هندسي مقيم في الموقع.
    - التوريد سيتم عبر قنواتنا المعتمدة لضمان عدم تأثر الجدول الزمني.
    
    2. العرض المالي الأولي:
    - التكلفة التقديرية لتنفيذ الأعمال المذكورة تبلغ حوالي {budget} ريال سعودي (خاضعة للتفصيل في جداول الكميات).
    
    3. الامتثال والجودة:
    - نلتزم بكافة اشتراطات السلامة المهنية (OSHA) واللوائح البلدية المعمول بها.
    """
    
    return jsonify({
        "status": "success",
        "proposal": technical_proposal
    })

# نقطة الدخول لـ Vercel
if __name__ == '__main__':
    app.run()
