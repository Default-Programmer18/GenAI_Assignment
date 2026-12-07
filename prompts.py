pair1={
      "paper_a":
          """In recent years, deep neural networks have yielded immense
          success on speech recognition, computer vision and natural
          language processing. However, the exploration of deep neu
          ral networks on recommender systems has received relatively
          less scrutiny. In this work, we strive to develop techniques
          based on neural networks to tackle the key problem in rec
          ommendation — collaborative filtering — on the basis of
          implicit feedback.
          Although some recent work has employed deep learning
          for recommendation, they primarily used it to model auxil
          iary information, such as textual descriptions of items and
          acoustic features of musics. When it comes to model the key
          factor in collaborative filtering — the interaction between
          user and item features, they still resorted to matrix factor
          ization and applied an inner product on the latent features
          of users and items.
          By replacing the inner product with a neural architecture
          that can learn an arbitrary function from data, we present
          a general framework named NCF, short for Neural network
          based Collaborative Filtering. NCF is generic and can ex
          press and generalize matrix factorization under its frame
          work. To supercharge NCF modelling with non-linearities,
          we propose to leverage a multi-layer perceptron to learn the
          user–item interaction function. Extensive experiments on
          two real-world datasets show significant improvements of our
          proposed NCF framework over the state-of-the-art methods.
          Empirical evidence shows that using deeper layers of neural
          networks offers better recommendation performance""",
      "paper_b":
            """ Embedding based models have been the state of the art in collabora
            tive filtering for over a decade. Traditionally, the dot product or higher
            order equivalents have been used to combine two or more embeddings,
            e.g., most notably in matrix factorization. In recent years, it was sug
            gested to replace the dot product with a learned similarity e.g. using a
            multilayer perceptron (MLP). This approach is often referred to as neural
            collaborative filtering (NCF). In this work, we revisit the experiments of
            the NCF paper that popularized learned similarities using MLPs. First,
            we show that with a proper hyperparameter selection, a simple dot prod
            uct substantially outperforms the proposed learned similarities. Second,
            while a MLP can in theory approximate any function, we show that it is
            non-trivial to learn a dot product with an MLP. Finally, we discuss prac
            tical issues that arise when applying MLP based similarities and show
            that MLPs are too costly to use for item recommendation in production
            environments while dot products allow to apply very efficient retrieval al
            gorithms. We conclude that MLPs should be used with care as embedding
            combiner and that dot products might be a better default choice."""

       }

pair2={
      "paper_a":
            """We study empirical scaling laws for language model performance on the cross-entropy loss.
            The loss scales as a power-law with model size, dataset size, and the amount of compute
            used for training, with some trends spanning more than seven orders of magnitude. Other
            architectural details such as network width or depth have minimal effects within a wide
            range. Simple equations govern the dependence of overfitting on model/dataset size and the
            dependence of training speed on model size. These relationships allow us to determine the
            optimal allocation of a fixed compute budget. Larger models are significantly more sample
            efficient, such that optimally compute-efficient training involves training very large models
            on a relatively modest amount of data and stopping significantly before convergence.""",
      "paper_b":
            """We investigate the optimal model size and number of tokens for training a transformer language model
            under a given compute budget. We find that current large language models are significantly under
            trained, a consequence of the recent focus on scaling language models whilst keeping the amount of
            training data constant. By training over 400 language models ranging from 70 million to over 16 billion
            parameters on 5 to 500 billion tokens, we find that for compute-optimal training, the model size and
            the number of training tokens should be scaled equally: for every doubling of model size the number
            of training tokens should also be doubled. We test this hypothesis by training a predicted compute
            optimal model, Chinchilla, that uses the same compute budget as Gopher but with 70B parameters and
            4 more more data. Chinchilla uniformly and significantly outperforms Gopher (280B), GPT-3 (175B),
            Jurassic-1 (178B), and Megatron-Turing NLG (530B) on a large range of downstream evaluation tasks.
            This also means that Chinchilla uses substantially less compute for fine-tuning and inference, greatly
            facilitating downstream usage. As a highlight, Chinchilla reaches a state-of-the-art average accuracy of
            67.5% on the MMLU benchmark, greater than a 7% improvement over Gopher"""
      
      }
pair3={
      "paper_a":
            """Attention mechanisms have seen wide adop
            tion in neural NLP models. In addition to
            improving predictive performance, these are
            often touted as affording transparency: mod
            els equipped with attention provide a distribu
            tion over attended-to input units, and this is
            often presented (at least implicitly) as com
            municating the relative importance of inputs.
            However, it is unclear what relationship ex
            ists between attention weights and model out
            puts. In this work we perform extensive exper
            iments across a variety of NLP tasks that aim
            to assess the degree to which attention weights
            provide meaningful “explanations" for predic
            tions. We find that they largely do not. For
            example, learned attention weights are fre
            quently uncorrelated with gradient-based mea
            sures of feature importance, and one can iden
            tify very different attention distributions that
            nonetheless yield equivalent predictions. Our
            findings show that standard attention mod
            ules do not provide meaningful explanations
            and should not be treated as though they do.""",
      "paper_b":
            """Attention mechanisms play a central role in
            NLPsystems, especially within recurrent neu
            ral network (RNN) models. Recently, there
            has been increasing interest in whether or
            not the intermediate representations offered by
            these modules may be used to explain the rea
            soning for a model’s prediction, and conse
            quently reach insights regarding the model’s
            decision-making process.
            A recent paper
            claims that ‘Attention is not Explanation’ (Jain
            and Wallace, 2019). We challenge many of
            the assumptions underlying this work, argu
            ing that such a claim depends on one’s defi
            nition of explanation, and that testing it needs
            to take into account all elements of the model.
            We propose four alternative tests to determine
            when/whether attention can be used as ex
            planation: a simple uniform-weights baseline;
            a variance calibration based on multiple ran
            dom seed runs; a diagnostic framework using
            frozen weights from pretrained models; and an
            end-to-end adversarial attention training pro
            tocol. Each allows for meaningful interpreta
            tion of attention mechanisms in RNN models.
            We show that even when reliable adversarial
            distributions can be found, they don’t perform
            well on the simple diagnostic, indicating that
            prior work does not disprove the usefulness of
            attention mechanisms for explainability."""
}
